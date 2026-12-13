import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ww import manifest


MINIMAL = {
    "schema": "whitewraith.oracle/v1",
    "run_id": "S01-A-20261212T000000Z-abcdef",
    "scenario": "S01",
    "profile": "A",
    "profile_kind": "cvm-interp",
    "tasking": {"frame": "WWT1", "mode": "lzss"},
    "artifacts": {},
    "events": [{"t_mono_ns": 1, "type": "canary", "id": "WW-CANARY-S01-A-0011aabb"}],
    "canaries": [{"id": "WW-CANARY-S01-A-0011aabb", "hits": [{"where": "mem:anon"}]}],
    "expected_detections": ["yara:WW_Canary"],
}


class ManifestTests(unittest.TestCase):
    def test_minimal_manifest_valid(self):
        self.assertEqual(manifest.validate(MINIMAL), [])

    def test_rejects_bad_profile(self):
        bad = dict(MINIMAL, profile="X")
        self.assertNotEqual(manifest.validate(bad), [])

    def test_rejects_missing_fields(self):
        bad = {k: v for k, v in MINIMAL.items() if k != "canaries"}
        self.assertNotEqual(manifest.validate(bad), [])

    def test_sign_verify_when_available(self):
        if not manifest.have_ssh_keygen():
            self.skipTest("ssh-keygen missing")
        import tempfile

        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            paths = manifest.keygen(td / "key")
            path = manifest.write(MINIMAL, td / "manifest.json")
            sig = manifest.sign(path, Path(paths["key"]))
            self.assertTrue(sig.exists())
            self.assertTrue(manifest.verify(path, Path(paths["allowed_signers"])))
            path.write_text(path.read_text().replace("S01", "S02"))
            self.assertFalse(manifest.verify(path, Path(paths["allowed_signers"])))


if __name__ == "__main__":
    unittest.main()
