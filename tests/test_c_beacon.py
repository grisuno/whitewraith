import os
import socket
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BEACON = ROOT / "build" / "bin" / "ww_beacon"
MOCK = ROOT / "build" / "bin" / "ww_mock_c2"


@unittest.skipUnless(BEACON.exists() and MOCK.exists(), "C beacon not built (make tools)")
class CBeaconTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="ww-cbeacon-"))
        self.key_bytes = os.urandom(32)
        self.key = self.tmp / "key.aes"
        self.key.write_bytes(self.key_bytes)
        s = socket.socket()
        s.bind(("127.0.0.1", 0))
        self.port = s.getsockname()[1]
        s.close()

    def _run(self, command: str, extra: list[str] | None = None):
        log = self.tmp / "mock.log"
        with open(log, "w") as fh:
            mock = subprocess.Popen(
                [str(MOCK), "--port", str(self.port), "--key", self.key_bytes.hex(), "--command", command],
                stdout=fh,
                stderr=subprocess.STDOUT,
            )
        try:
            for _ in range(100):
                if "mock c2 on" in log.read_text(errors="replace"):
                    break
                time.sleep(0.05)
            cmd = [
                str(BEACON),
                "--c2", f"http://127.0.0.1:{self.port}",
                "--client-id", "ww-c-test",
                "--key", str(self.key),
                "--once",
            ] + (extra or [])
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        finally:
            mock.terminate()
            mock.wait(timeout=5)
        return proc, log.read_text(errors="replace")

    def test_id_roundtrip(self):
        proc, log = self._run("id")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn('"command":"id"', log)
        self.assertIn('"output":"id=ww-c-test', log)
        self.assertIn('"status":"ok"', log)

    def test_execute_compiles_in_memory(self):
        minigcc = ROOT / "build" / "bin" / "minigcc"
        ld = ROOT / "build" / "bin" / "ld"
        if not minigcc.exists() or not ld.exists():
            self.skipTest("sibling toolchain not built")
        src = b"static long c; int main(void){ c = c + 7; return (int)c; }"
        proc, log = self._run(
            "execute " + src.hex(),
            extra=["--minigcc", str(minigcc), "--ld", str(ld)],
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn('"output":"executed ret=7"', log)

    def test_module_resident_across_commands(self):
        minigcc = ROOT / "build" / "bin" / "minigcc"
        ld = ROOT / "build" / "bin" / "ld"
        if not minigcc.exists() or not ld.exists():
            self.skipTest("sibling toolchain not built")
        src = b"static long c; int bump(void){ c = c + 1; return (int)c; } int main(void){ return bump(); }"
        log = self.tmp / "mock3.log"
        with open(log, "w") as fh:
            mock = subprocess.Popen(
                [str(MOCK), "--port", str(self.port), "--key", self.key_bytes.hex(),
                 "--command", f"load m1 {src.hex()}"],
                stdout=fh, stderr=subprocess.STDOUT,
            )
        try:
            for _ in range(100):
                if "mock c2 on" in log.read_text(errors="replace"):
                    break
                time.sleep(0.05)
            cmd = [
                str(BEACON),
                "--c2", f"http://127.0.0.1:{self.port}",
                "--client-id", "ww-c-test",
                "--key", str(self.key),
                "--once",
                "--minigcc", str(minigcc),
                "--ld", str(ld),
            ]
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        finally:
            mock.terminate()
            mock.wait(timeout=5)
        text = log.read_text(errors="replace")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn('"output":"module m1 resident"', text)


if __name__ == "__main__":
    unittest.main()
