"""Reserve at most one read-only continuation per assignment and scope revision."""

import argparse
import os
import re
import sqlite3
import sys
import tempfile
from contextlib import closing
from pathlib import Path

ROLES = ("lead", "watcher", *(f"R{i:02}" for i in range(1, 11)))
RUN_STOPS = {"observer_lost", "scope_changed", "budget_closed"}
SECURITY_STOPS = {"provider_block", "endpoint_block", "endpoint_alert"}
TASK_STOPS = SECURITY_STOPS | {"unknown_timeout", "unknown_effect", "cancelled"}
EVENTS = (
    RUN_STOPS
    | TASK_STOPS
    | {"running", "wait_elapsed", "complete", "transport_timeout"}
)


def reference(value):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,79}", value):
        raise argparse.ArgumentTypeError(
            "use an opaque reference of at most 80 characters"
        )
    return value


def connect(path, readonly=False):
    mode = "ro" if readonly else "rw"
    return sqlite3.connect(path.resolve().as_uri() + f"?mode={mode}", uri=True)


def initialize(path):
    # An existing ledger may contain a hold or a reserved continuation.
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=".watch-init-")
    os.chmod(tmp_name, 0o600)
    os.close(fd)
    tmp_path = Path(tmp_name)
    try:
        with closing(connect(tmp_path)) as db, db:
            db.execute(
                "CREATE TABLE events (role TEXT, id TEXT, status TEXT, PRIMARY KEY (role, id))"
            )
            db.execute(
                "CREATE TABLE states (role TEXT PRIMARY KEY, disposition TEXT, reason TEXT, checkpoint TEXT, ping_used INTEGER NOT NULL DEFAULT 0)"
            )
        os.link(tmp_path, path)
    finally:
        if tmp_path.exists():
            tmp_path.unlink()


def role_row(db, role):
    row = db.execute(
        "SELECT disposition, reason, checkpoint, ping_used FROM states WHERE role = ?",
        (role,),
    ).fetchone()
    return row or ("ready", None, None, 0)


def snapshot(db, role):
    disposition, reason, checkpoint, _ = role_row(db, role)
    if reason in SECURITY_STOPS:
        return "hold", reason, checkpoint
    run_hold = db.execute("SELECT reason FROM states WHERE role = '*'").fetchone()
    if run_hold:
        return "hold", run_hold[0], checkpoint
    return disposition, reason, checkpoint


def record_event(db, args):
    db.execute("BEGIN IMMEDIATE")
    receipt = db.execute(
        "INSERT OR IGNORE INTO events VALUES (?, ?, ?)",
        (args.role, args.event_id, args.status),
    )
    if not receipt.rowcount:
        stored = db.execute(
            "SELECT status FROM events WHERE role = ? AND id = ?",
            (args.role, args.event_id),
        ).fetchone()
        if stored and stored[0] != args.status:
            raise ValueError(
                f"Conflicting status for {args.role} {args.event_id}: {stored[0]} vs {args.status}"
            )
        return "duplicate"

    role_state, role_reason, _, ping_used = role_row(db, args.role)
    run_hold = db.execute("SELECT reason FROM states WHERE role = '*'").fetchone()

    if role_reason in SECURITY_STOPS:
        if args.status in RUN_STOPS:
            db.execute(
                "INSERT OR REPLACE INTO states VALUES ('*', 'hold', ?, NULL, 0)",
                (args.status,),
            )
        return "held"

    new_security_stop = args.status in SECURITY_STOPS
    effective_hold = role_state == "hold" or run_hold is not None
    if effective_hold and args.status not in RUN_STOPS and not new_security_stop:
        return "held"

    new_ping_used = ping_used
    checkpoint_update = None

    if args.status in RUN_STOPS or args.status in TASK_STOPS:
        disposition = "hold"
    elif role_state == "complete":
        return "complete"
    elif args.status == "complete":
        disposition = "complete"
        checkpoint_update = args.read_checkpoint
    elif args.status == "transport_timeout":
        safe = (
            args.role.startswith("R")
            and args.inactive
            and args.read_checkpoint
            and args.within_limits
        )
        if safe and not ping_used:
            disposition = "ping"
            new_ping_used = 1
            checkpoint_update = args.read_checkpoint
        else:
            disposition = "hold"
    else:
        disposition = "wait" if role_state == "ping" else role_state
        checkpoint_update = args.read_checkpoint

    db.execute(
        """INSERT INTO states VALUES (?, ?, ?, ?, ?)
           ON CONFLICT(role) DO UPDATE SET disposition=excluded.disposition,
               reason=excluded.reason,
               checkpoint=COALESCE(excluded.checkpoint, states.checkpoint),
               ping_used=MAX(states.ping_used, excluded.ping_used)""",
        (args.role, disposition, args.status, checkpoint_update, new_ping_used),
    )
    if args.status in RUN_STOPS or (
        disposition == "hold" and args.role in {"lead", "watcher"}
    ):
        db.execute(
            "INSERT OR REPLACE INTO states VALUES ('*', 'hold', ?, NULL, 0)",
            (args.status,),
        )
    return "wait" if args.status in {"running", "wait_elapsed"} else disposition


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init").add_argument("state", type=Path)
    event = commands.add_parser("event")
    event.add_argument("state", type=Path)
    event.add_argument("role", choices=ROLES)
    event.add_argument("event_id", type=reference)
    event.add_argument("status", choices=sorted(EVENTS))
    event.add_argument("--inactive", action="store_true")
    event.add_argument("--read-checkpoint", type=reference)
    event.add_argument("--within-limits", action="store_true")
    status = commands.add_parser("status")
    status.add_argument("state", type=Path)
    status.add_argument("role", choices=ROLES)
    args = parser.parse_args()
    try:
        if args.command == "init":
            initialize(args.state)
            print("ready")
        elif args.command == "status":
            with closing(connect(args.state, readonly=True)) as db, db:
                db.execute("BEGIN")
                state, reason, checkpoint = snapshot(db, args.role)
            print(
                *(
                    field
                    for field in ("status", args.role, state, reason, checkpoint)
                    if field
                )
            )
        else:
            with closing(connect(args.state)) as db, db:
                decision = record_event(db, args)
                _, _, checkpoint = snapshot(db, args.role)
            fields = [decision, args.role]
            if checkpoint and decision in {"ping", "hold", "held"}:
                fields.append(checkpoint)
            print(*fields)
    except ValueError as err:
        print(str(err), file=sys.stderr)
        return 1
    except (OSError, sqlite3.Error):
        print("Watcher state unavailable. Hold dispatch.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
