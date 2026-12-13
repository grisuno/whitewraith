import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ww import report

MANIFEST = {
    "profile": "B",
    "profile_kind": "cvm-jit",
    "events": [
        {"type": "mem.region", "addr": "0x1000", "perms": "rwxp", "backed": "anon", "path": ""},
        {"type": "mem.region", "addr": "0x2000", "perms": "r-xp", "backed": "anon", "path": "[vdso]"},
        {"type": "mem.magic", "kind": "elf", "addr": "0x2000"},
        {"type": "mem.magic", "kind": "cvm", "addr": "0x1000"},
        {"type": "canary.hit", "addr": "0x1000", "perms": "rwxp"},
        {"type": "canary.hit", "addr": "0x2000", "perms": "r-xp"},
        {"type": "mem.mprotect", "prot": "PROT_READ|PROT_EXEC", "addr": "0x1000", "len": 4096},
        {"type": "proc.exec", "path": "/proc/self/fd/5", "argv": ["x"]},
    ],
}


class ReportTests(unittest.TestCase):
    def test_signals(self):
        sig = report.signals(MANIFEST)
        self.assertEqual(sig["anon_exec_regions"], 1)
        self.assertEqual(sig["anon_rwx_regions"], 1)
        self.assertEqual(sig["elf_magic_non_vdso"], 0)
        self.assertEqual(sig["cvm_magic"], 1)
        self.assertEqual(sig["canary_in_memory"], 2)
        self.assertEqual(sig["mprotect_exec"], 1)
        self.assertEqual(sig["exec_from_memfd"], 0)

    def test_matrix_markdown(self):
        md = report.to_markdown({"B": report.signals(MANIFEST)})
        self.assertIn("| anon_rwx_regions | 1 |", md)


if __name__ == "__main__":
    unittest.main()
