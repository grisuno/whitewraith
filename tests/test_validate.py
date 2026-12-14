import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ww import validate

SIGMA_RULES = ROOT / "rules" / "sigma"


def _yaml_available() -> bool:
    try:
        import yaml  # noqa: F401
    except ImportError:
        return False
    return True


class BenignSemanticsTests(unittest.TestCase):
    def test_sigma_fp_on_benign_profile_is_not_a_failure(self):
        if not _yaml_available():
            self.skipTest("pyyaml missing")
        man = {
            "profile": "N",
            "events": [{"type": "proc.exec", "path": "/memfd:benign", "argv": ["/memfd:benign"]}],
            "expected_detections": [],
        }
        rep = validate.Report()
        validate.validate_sigma([man], rep, SIGMA_RULES)
        hits = [r for r in rep.results if r.rule == "ww_memfd_exec"]
        self.assertTrue(hits)
        self.assertEqual(hits[0].status, "FP")
        agg = rep.summary()["sigma:ww_memfd_exec"]
        self.assertEqual(agg["fp"], 1)
        self.assertEqual(rep.failed(), [])

    def test_expectations_cross_check_warns_without_signal(self):
        man = {
            "profile": "A",
            "events": [
                {"t_mono_ns": 1, "type": "canary.hit", "addr": "0x1000", "perms": "r-xp"},
                {"t_mono_ns": 2, "type": "mem.region", "addr": "0x1000", "perms": "r-xp",
                 "backed": "anon", "path": ""},
            ],
            "tasking": {"frame": "WWT1", "mode": "lzss", "sha256": "00"},
            "expected_detections": ["yara:WW_Canary", "sigma:ww_memfd_exec"],
        }
        rep = validate.Report()
        validate.validate_expectations([man], rep)
        row = [r for r in rep.results if r.rule == "expectations"][0]
        self.assertEqual(row.status, "WARN")
        self.assertIn("declared without signal: sigma:ww_memfd_exec", row.detail)
        self.assertEqual(rep.failed(), [])

    def test_expectations_cross_check_passes_when_supported(self):
        man = {
            "profile": "A",
            "events": [
                {"t_mono_ns": 1, "type": "canary.hit", "addr": "0x1000", "perms": "r-xp"},
                {"t_mono_ns": 2, "type": "mem.region", "addr": "0x1000", "perms": "r-xp",
                 "backed": "anon", "path": ""},
            ],
            "tasking": {"frame": "WWT1", "mode": "lzss", "sha256": "00"},
            "expected_detections": ["yara:WW_Canary", "suricata:sid1000001"],
        }
        rep = validate.Report()
        validate.validate_expectations([man], rep)
        self.assertEqual(rep.results[0].status, "PASS")

    def test_precision_reported_with_and_without_known_fp(self):
        rep = validate.Report()
        rep.add(validate.RuleResult("yara", "R", "A", True, True, "PASS"))
        rep.add(validate.RuleResult("yara", "R", "B", False, True, "KNOWN-FP"))
        agg = rep.summary()["yara:R"]
        self.assertEqual(agg["tp"], 1)
        self.assertEqual(agg["known_fp"], 1)
        self.assertEqual(agg["precision"], 1.0)
        self.assertEqual(agg["precision_incl_known_fp"], 0.5)


if __name__ == "__main__":
    unittest.main()
