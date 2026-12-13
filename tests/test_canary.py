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


if __name__ == "__main__":
    unittest.main()
