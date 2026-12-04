import os
import platform
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WATCH = [sys.executable, str(ROOT / "scripts" / "watch.py")]
SAFE_READ = ["--inactive", "--read-checkpoint", "C02", "--within-limits"]


class HostPreflight(unittest.TestCase):
    @unittest.skipUnless(os.name == "posix", "the bundled shell check runs on POSIX")
    def test_actual_identity_and_local_time(self):
        import pwd

        started = datetime.now().astimezone().replace(microsecond=0)
        output = subprocess.check_output(
            ["sh", ROOT / "scripts" / "preflight.sh"],
            env={
                **os.environ,
                "USER": "unused-test-name",
                "LOGNAME": "unused-test-name",
            },
            text=True,
        )
        system, user, clock = output.splitlines()
        self.assertEqual(
            system, f"System (OS and host): {platform.system()} {platform.node()}"
        )
        self.assertEqual(user, f"Effective user: {pwd.getpwuid(os.geteuid()).pw_name}")
        stamp = datetime.strptime(clock, "Local time: %Y-%m-%dT%H:%M:%S%z")
        self.assertEqual(stamp.utcoffset(), stamp.astimezone().utcoffset())
        self.assertLessEqual(started, stamp)
        self.assertLessEqual(stamp, datetime.now().astimezone())


class WatcherDecisions(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.state = Path(folder.name) / "watch.sqlite"
        subprocess.run([*WATCH, "init", self.state], check=True, capture_output=True)

    def event(self, role, event_id, status, *flags):
        return subprocess.check_output(
            [*WATCH, "event", self.state, role, event_id, status, *flags], text=True
        ).strip()

    def test_one_continuation_on_concurrent_redelivery_and_restart(self):
        def deliver(_):
            return self.event("R01", "evt1", "transport_timeout", *SAFE_READ)

        with ThreadPoolExecutor(max_workers=2) as pool:
            self.assertCountEqual(
                pool.map(deliver, range(2)), ["ping R01 C02", "duplicate R01"]
            )
        self.assertEqual(
            self.event("R01", "evt2", "transport_timeout", *SAFE_READ), "hold R01 C02"
        )

    def test_wait_and_completion_do_not_restart_a_worker(self):
        self.assertEqual(self.event("R02", "evt1", "wait_elapsed"), "wait R02")
        self.assertEqual(self.event("R02", "evt2", "complete"), "complete R02")
        self.assertEqual(
            self.event("R02", "evt3", "transport_timeout", *SAFE_READ), "complete R02"
        )

    def test_stop_events_override_timeout_flags(self):
        for index, signal in enumerate(
            (
                "provider_block",
                "endpoint_block",
                "endpoint_alert",
                "unknown_timeout",
                "unknown_effect",
                "cancelled",
            ),
            1,
        ):
            role = f"R{index:02}"
            with self.subTest(signal=signal):
                self.assertEqual(
                    self.event(role, "evt1", signal, *SAFE_READ), f"hold {role} C02"
                )
                self.assertEqual(
                    self.event(role, "evt2", "transport_timeout", *SAFE_READ),
                    f"held {role} C02",
                )

    def test_require_all_three_resume_conditions(self):
        for role, flags in (
            ("R01", SAFE_READ[1:]),
            ("R02", SAFE_READ[:-1]),
            ("R03", ["--inactive", "--within-limits"]),
        ):
            expected = (
                f"hold {role} C02" if "--read-checkpoint" in flags else f"hold {role}"
            )
            self.assertEqual(
                self.event(role, "evt1", "transport_timeout", *flags), expected
            )

    def test_block_preserves_last_safe_checkpoint_after_restart(self):
        self.assertEqual(
            self.event("R04", "evt1", "running", "--read-checkpoint", "C08"), "wait R04"
        )
        self.assertEqual(self.event("R04", "evt2", "provider_block"), "hold R04 C08")
        self.assertEqual(self.event("R04", "evt3", "unknown_timeout"), "held R04 C08")
        receipt = subprocess.check_output(
            [*WATCH, "status", self.state, "R04"], text=True
        ).strip()
        self.assertEqual(receipt, "status R04 hold provider_block C08")

    def test_newer_run_hold_invalidates_a_reserved_ping(self):
        self.assertEqual(
            self.event("R01", "evt1", "transport_timeout", *SAFE_READ), "ping R01 C02"
        )
        self.assertEqual(self.event("setup", "evt2", "capture_lost"), "hold setup")
        receipt = subprocess.check_output(
            [*WATCH, "status", self.state, "R01"], text=True
        ).strip()
        self.assertEqual(receipt, "status R01 hold capture_lost C02")

    def test_progress_after_reservation_cannot_issue_another_ping(self):
        self.event("R01", "evt1", "transport_timeout", *SAFE_READ)
        self.assertEqual(self.event("R01", "evt2", "running"), "wait R01")
        receipt = subprocess.check_output(
            [*WATCH, "status", self.state, "R01"], text=True
        ).strip()
        self.assertEqual(receipt, "status R01 ping running C02")
        self.assertEqual(
            self.event("R01", "evt3", "transport_timeout", *SAFE_READ), "hold R01 C02"
        )

    def test_lost_visibility_holds_other_roles(self):
        self.assertEqual(self.event("watcher", "evt1", "observer_lost"), "hold watcher")
        self.assertEqual(
            self.event("R01", "evt2", "transport_timeout", *SAFE_READ), "held R01"
        )

    def test_existing_or_missing_ledger_cannot_reset_a_hold(self):
        self.event("R04", "evt1", "provider_block")
        second_init = subprocess.run(
            [*WATCH, "init", self.state], check=False, capture_output=True
        )
        self.assertNotEqual(second_init.returncode, 0)
        self.assertEqual(
            self.event("R04", "evt2", "transport_timeout", *SAFE_READ), "held R04"
        )
        missing = self.state.with_name("missing.sqlite")
        event = subprocess.run(
            [*WATCH, "event", missing, "R04", "evt3", "running"],
            check=False,
            capture_output=True,
        )
        self.assertNotEqual(event.returncode, 0)
        self.assertFalse(missing.exists())


if __name__ == "__main__":
    unittest.main()
