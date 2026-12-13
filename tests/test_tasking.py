import os
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ww import tasking

KEY = bytes(range(32))


class TaskingTests(unittest.TestCase):
    def test_lzss_roundtrip(self):
        rng = random.Random(7)
        for n in (0, 1, 5, 100, 300, 2048, 5000):
            data = bytes(rng.choice(b"abcdefgh \n") for _ in range(n))
            self.assertEqual(tasking.lzss_decode(tasking.lzss_encode(data), n), data)

    def test_frame_roundtrip_all_modes(self):
        data = b"#include <stdint.h>\nint main(void){return 0;}\n" * 3
        for mode in (tasking.MODE_LZSS, tasking.MODE_AES, tasking.MODE_AES_LZSS):
            frame = tasking.pack(data, mode, KEY)
            self.assertEqual(frame[:4], b"WWT1")
            self.assertEqual(frame[4], mode)
            self.assertEqual(tasking.unpack(frame, KEY), data)

    def test_aes_requires_key(self):
        with self.assertRaises(ValueError):
            tasking.pack(b"x", tasking.MODE_AES, None)

    def test_bad_magic(self):
        with self.assertRaises(ValueError):
            tasking.unpack(b"NOPE" + b"\x00" * 20)

    def test_truncated(self):
        frame = tasking.pack(b"hello world", tasking.MODE_LZSS)
        with self.assertRaises(ValueError):
            tasking.unpack(frame[:-5])

    def test_c_interop_when_built(self):
        launcher = ROOT / "build" / "bin" / "ww_launch"
        if not launcher.exists():
            self.skipTest("ww_launch not built")
        payload = bytes(range(256)) * 4 + b"whitewraith" * 20
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "in.bin"
            out = Path(td) / "out.wwt1"
            src.write_bytes(payload)
            subprocess.run([str(launcher), "--pack", "0", "--source", str(src), "--out", str(out)], check=True)
            self.assertEqual(tasking.unpack(out.read_bytes()), payload)


if __name__ == "__main__":
    unittest.main()
