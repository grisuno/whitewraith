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

    def test_c_unpack_interop_when_built(self):
        launcher = ROOT / "build" / "bin" / "ww_launch"
        if not launcher.exists():
            self.skipTest("ww_launch not built")
        rng = random.Random(11)
        payloads = (b"", bytes(rng.choice(b"abcdefgh \n") for _ in range(4096)))
        with tempfile.TemporaryDirectory() as td:
            frame = Path(td) / "in.wwt1"
            out = Path(td) / "out.bin"
            keyfile = Path(td) / "key.bin"
            keyfile.write_bytes(KEY)
            for payload in payloads:
                for mode in (tasking.MODE_LZSS, tasking.MODE_AES_LZSS):
                    frame.write_bytes(tasking.pack(payload, mode, KEY))
                    cmd = [str(launcher), "--unpack", str(frame), "--out", str(out)]
                    if mode != tasking.MODE_LZSS:
                        cmd += ["--key", str(keyfile)]
                    subprocess.run(cmd, check=True)
                    self.assertEqual(out.read_bytes(), payload, (mode, len(payload)))

    def test_c_rejects_orig_zero_with_payload(self):
        launcher = ROOT / "build" / "bin" / "ww_launch"
        if not launcher.exists():
            self.skipTest("ww_launch not built")
        frame = tasking.pack(b"whitewraith " * 100, tasking.MODE_LZSS)
        lying = frame[:12] + (0).to_bytes(4, "little") + frame[16:]
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "in.wwt1"
            out = Path(td) / "out.bin"
            src.write_bytes(lying)
            proc = subprocess.run([str(launcher), "--unpack", str(src), "--out", str(out)])
            self.assertNotEqual(proc.returncode, 0)

    def test_lying_orig_rejected(self):
        data = b"whitewraith " * 100
        frame = tasking.pack(data, tasking.MODE_LZSS)
        orig = int.from_bytes(frame[12:16], "little")
        lying = frame[:12] + (orig - 1).to_bytes(4, "little") + frame[16:]
        with self.assertRaises(ValueError):
            tasking.unpack(lying)


if __name__ == "__main__":
    unittest.main()
