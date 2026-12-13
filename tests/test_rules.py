import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

RULES = ROOT / "rules"


class RulePackTests(unittest.TestCase):
    def test_suricata_rules_have_real_magic(self):
        text = (RULES / "suricata" / "ww_tasking.rules").read_text()
        self.assertIn('content:"WWT1"; depth:4;', text)
        self.assertIn("sid:1000001", text)

    def test_sigma_yaml_parses(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("pyyaml missing")
        files = list((RULES / "sigma").rglob("*.yml"))
        self.assertGreaterEqual(len(files), 2)
        for f in files:
            rule = yaml.safe_load(f.read_text())
            self.assertIn("detection", rule, f)
            self.assertIn("logsource", rule, f)

    def test_yara_compiles(self):
        try:
            import yara
        except ImportError:
            self.skipTest("yara-python missing")
        for f in (RULES / "yara").glob("*.yar"):
            yara.compile(filepath=str(f))

    def test_volatility_plugin_compiles(self):
        import py_compile

        py_compile.compile(str(RULES / "volatility" / "ww_cvm_scan.py"), doraise=True)

    def test_attack_layer_json(self):
        layer = json.loads((ROOT / "exports" / "attack-layer.json").read_text())
        ids = {t["techniqueID"] for t in layer["techniques"]}
        for tid in ("T1127", "T1027", "T1620", "T1071.001"):
            self.assertIn(tid, ids)

    def test_scenario_expected_detections_are_namespaced(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("pyyaml missing")
        sc = yaml.safe_load((ROOT / "scenarios" / "S01_compile_on_victim" / "scenario.yaml").read_text())
        allowed = {"yara", "sigma", "suricata", "falco", "zeek", "capa", "volatility"}
        for profile, dets in sc["expected_detections"].items():
            for d in dets:
                self.assertIn(d.split(":")[0], allowed, f"{profile}: {d}")


if __name__ == "__main__":
    unittest.main()
