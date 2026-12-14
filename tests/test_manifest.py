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

    def test_merkle_root_is_order_independent(self):
        a, b = "0" * 64, "1" * 64
        self.assertEqual(manifest.merkle_root([a, b]), manifest.merkle_root([b, a]))
        self.assertNotEqual(manifest.merkle_root([a]), manifest.merkle_root([b]))

    def test_pack_binding_detects_tamper(self):
        import tempfile

        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            (td / "strace.log").write_text("trace")
            (td / "dump").mkdir()
            (td / "dump" / "mem_1_0x1.bin").write_bytes(b"\x01")
            binding = manifest.pack_binding(td)
            man = dict(MINIMAL, pack=binding)
            self.assertEqual(manifest.validate(man), [])
            self.assertEqual(manifest.verify_pack(man, td), [])
            (td / "dump" / "mem_1_0x1.bin").write_bytes(b"\x02")
            self.assertTrue(any("modified" in e for e in manifest.verify_pack(man, td)))
            (td / "extra.bin").write_bytes(b"x")
            self.assertTrue(any("unbound" in e for e in manifest.verify_pack(man, td)))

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
