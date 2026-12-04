import os
import platform
import subprocess
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class HostPreflight(unittest.TestCase):
    @unittest.skipUnless(os.name == "posix", "the bundled shell check runs on POSIX")
    def test_actual_identity_and_local_time(self):
        import pwd

        started = datetime.now().astimezone().replace(microsecond=0)
        output = subprocess.check_output(
            ["sh", ROOT / "scripts" / "preflight.sh"],
            env={**os.environ, "USER": "unused-test-name", "LOGNAME": "unused-test-name"},
            text=True,
        )
        system, user, clock = output.splitlines()
        self.assertEqual(system, f"System (OS and host): {platform.system()} {platform.node()}")
        self.assertEqual(user, f"Effective user: {pwd.getpwuid(os.geteuid()).pw_name}")
        stamp = datetime.strptime(clock, "Local time: %Y-%m-%dT%H:%M:%S%z")
        self.assertEqual(stamp.utcoffset(), stamp.astimezone().utcoffset())
        self.assertLessEqual(started, stamp)
        self.assertLessEqual(stamp, datetime.now().astimezone())


if __name__ == "__main__":
    unittest.main()
