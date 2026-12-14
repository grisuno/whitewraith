import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ww import runner

YAML = """\
id: S01
description: >-
  line one
  line two
profiles: [A, B, C]
expected_detections:
  A:
    - yara:WW_Canary
    - sigma:ww_compile_on_victim
  C-exec:
    - yara:WW_InMemory_ELF
"""


class RunnerYamlTests(unittest.TestCase):
    def test_fallback_parses_maps_sequences_and_block_scalars(self):
        got = runner._fallback_yaml(YAML)
        self.assertEqual(got["id"], "S01")
        self.assertEqual(got["description"], "line one line two")
        self.assertEqual(got["profiles"], ["A", "B", "C"])
        self.assertEqual(
            got["expected_detections"]["A"], ["yara:WW_Canary", "sigma:ww_compile_on_victim"]
        )
        self.assertEqual(got["expected_detections"]["C-exec"], ["yara:WW_InMemory_ELF"])

    def test_fallback_fails_loudly_on_garbage(self):
        with self.assertRaises(ValueError):
            runner._fallback_yaml("a: 1\n  stray continuation\n")

    def test_fallback_agrees_with_loader_on_real_scenarios(self):
        for path in sorted((ROOT / "scenarios").glob("*/scenario.yaml")):
            with self.subTest(path=path.parent.name):
                parsed = runner._fallback_yaml(path.read_text())
                self.assertEqual(parsed["id"], runner.load_scenario(path).id)


if __name__ == "__main__":
    unittest.main()
