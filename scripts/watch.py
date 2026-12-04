"""Reserve at most one read-only continuation per assignment and scope revision."""

import argparse
import os
import re
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

ROLES = ("lead", "setup", "watcher", *(f"R{i:02}" for i in range(1, 11)))
RUN_STOPS = {"capture_lost", "observer_lost", "scope_changed", "budget_closed"}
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


def connect(path):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)


def initialize(path):
    # An existing ledger may contain a hold or a reserved continuation.
    os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
    with closing(connect(path)) as db, db:
        db.execute(
            "CREATE TABLE events (role TEXT, id TEXT, status TEXT, PRIMARY KEY (role, id))"
        )
        db.execute(
            "CREATE TABLE states (role TEXT PRIMARY KEY, disposition TEXT, reason TEXT, checkpoint TEXT)"
        )


def snapshot(db, role):
    row = db.execute(
        "SELECT disposition, reason, checkpoint FROM states WHERE role = ?", (role,)
    ).fetchone()
    disposition, reason, checkpoint = row or ("ready", None, None)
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
        return "duplicate"

    state, reason, _ = snapshot(db, args.role)
    new_security_stop = args.status in SECURITY_STOPS and reason not in SECURITY_STOPS
    if state == "hold" and args.status not in RUN_STOPS and not new_security_stop:
        return "held"
    if args.status in RUN_STOPS or args.status in TASK_STOPS:
        disposition = "hold"
    elif state == "complete":
        return "complete"
    elif args.status == "complete":
        disposition = "complete"
    elif args.status == "transport_timeout":
        safe = args.inactive and args.read_checkpoint and args.within_limits
        disposition = "ping" if safe and state != "ping" else "hold"
    else:
        disposition = state

    db.execute(
        """INSERT INTO states VALUES (?, ?, ?, ?)
           ON CONFLICT(role) DO UPDATE SET disposition=excluded.disposition,
               reason=excluded.reason,
               checkpoint=COALESCE(excluded.checkpoint, states.checkpoint)""",
        (args.role, disposition, args.status, args.read_checkpoint),
    )
    if args.status in RUN_STOPS or (
        disposition == "hold" and args.role in {"lead", "watcher"}
    ):
        db.execute(
            "INSERT OR REPLACE INTO states VALUES ('*', 'hold', ?, NULL)",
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
            with closing(connect(args.state)) as db, db:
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
    except (OSError, sqlite3.Error):
        print("Watcher state unavailable. Hold dispatch.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
