import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ww import collector

TRACE = """1234 1700000000.000100 execve("/usr/bin/cvm", ["cvm", "/proc/self/fd/5"], 0x0) = 0
1234 1700000000.000200 memfd_create("ww-src", 0) = 5</memfd:ww-src>(deleted)
1234 1700000000.000300 mmap(NULL, 4096, PROT_READ|PROT_WRITE, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0) = 0x7f0000000000
1234 1700000000.000400 mmap(NULL, 4096, PROT_READ|PROT_WRITE, MAP_PRIVATE, 5</memfd:ww-src>(deleted), 0) = 0x7f0000001000
1234 1700000000.000500 mprotect(0x7f0000000000, 4096, PROT_READ|PROT_EXEC) = 0
1234 1700000000.000600 execveat(7</memfd:ww-elf>(deleted), "", ["/proc/self/fd/7"], NULL, AT_EMPTY_PATH) = 0
1234 1700000000.000700 openat(AT_FDCWD, "/run/bus.db", O_RDWR) = 3
"""


class CollectorTests(unittest.TestCase):
    def test_parse_strace_events(self):
        events = collector.parse_strace(TRACE, 0, Path("/run"))
        types = [e["type"] for e in events]
        self.assertIn("proc.exec", types)
        self.assertIn("memfd.create", types)
        self.assertIn("mem.mprotect", types)
        self.assertIn("file.open", types)
        execs = [e for e in events if e["type"] == "proc.exec"]
        self.assertTrue(any("memfd" in e.get("fd_path", "") for e in execs), execs)
        backed = {e["backed"] for e in events if e["type"] == "mem.mmap"}
        self.assertEqual(backed, {"anon", "memfd"})
        opens = [e for e in events if e["type"] == "file.open"]
        self.assertEqual(opens[0]["path"], "/run/bus.db")

    def test_openat_outside_run_dir_is_ignored(self):
        trace = '1 1700000000.0 openat(AT_FDCWD, "/etc/passwd", O_RDONLY) = 3\n'
        events = collector.parse_strace(trace, 0, Path("/run"))
        self.assertFalse([e for e in events if e["type"] == "file.open"])

    def test_backed_from_fd(self):
        self.assertEqual(collector._backed_from_fd("-1"), "anon")
        self.assertEqual(collector._backed_from_fd("5</memfd:ww-src>(deleted)"), "memfd")
        self.assertEqual(collector._backed_from_fd("3</etc/passwd>"), "file")


if __name__ == "__main__":
    unittest.main()
