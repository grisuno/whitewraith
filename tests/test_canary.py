import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from oracle import canary


class CanaryTests(unittest.TestCase):
    def test_contract_shape(self):
        token = canary.new_canary("S01", "CEXEC", "deadbeef")
        self.assertEqual(token, "WW-CANARY-S01-CEXEC-deadbeef")
        self.assertTrue(canary.validate(token))

    def test_rejects_non_contract(self):
        for bad in ("WW-CANARY-s01-A-deadbeef", "WW-CANARY-S01-A-XYZ", "canary", "WW-CANARY-S01-A-deadbee"):
            self.assertFalse(canary.validate(bad), bad)

    def test_extract(self):
        text = 'msg = "WW-CANARY-S01-A-0011aabb\\n"; other WW-CANARY-S01-B-0011aabb'
        found = canary.extract(text)
        self.assertEqual(found, ["WW-CANARY-S01-A-0011aabb", "WW-CANARY-S01-B-0011aabb"])

    def test_unique_nonce(self):
        a = canary.new_canary("S01", "A")
        b = canary.new_canary("S01", "A")
        self.assertNotEqual(a, b)

    def test_extra_segment_rejected(self):
        self.assertFalse(canary.validate("WW-CANARY-S01-A-B-12345678"))

    def test_c_and_python_agree(self):
        launcher = ROOT / "build" / "bin" / "ww_launch"
        if not launcher.exists():
            self.skipTest("ww_launch not built")
        corpus = [
            "WW-CANARY-S01-A-deadbeef",
            "WW-CANARY-S01-CEXEC-0123abcd",
            "WW-CANARY-S01-CREFLECT-ffffffff",
            "WW-CANARY-S01-A-B-12345678",
            "WW-CANARY-S01--12345678",
            "WW-CANARY-S01-A-1234567",
            "WW-CANARY-S01-A-123456789",
            "WW-CANARY-S01-A-1234567g",
            "WW-CANARY-s01-A-12345678",
            "WW-CANARY-S01-\u00c4-12345678",
            "WW-CANARY-",
            "XX-CANARY-S01-A-12345678",
            "WW-CANARY-S01-A-12345678::v1",
        ]
        for token in corpus:
            rc = subprocess.run(
                [str(launcher), "--canary-check", token], capture_output=True
            ).returncode
            self.assertEqual(rc == 0, canary.validate(token), token)


if __name__ == "__main__":
    unittest.main()
