import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ww.hostctl import BIN, HOST_BIN, CvmHost, compile_cvm

MODULE = b"""
static long counter;
int bump(void) {
    counter = counter + 1;
    return counter;
}
int main(void) {
    return bump();
}
"""

TOOLS_READY = HOST_BIN.exists() and (BIN / "minigcc").exists() and (BIN / "ld").exists()


@unittest.skipUnless(TOOLS_READY, "C core/toolchain not built (make && make tools)")
class ResidentModuleTests(unittest.TestCase):
    def test_compile_from_wwt1_and_resident_state(self):
        data = compile_cvm(MODULE)
        self.assertTrue(data.startswith(b"CVM\x04"))
        host = CvmHost().start()
        try:
            self.assertTrue(host.load("m1", data).startswith("ok"))
            self.assertEqual(host.call("m1", "bump"), "ok call m1 bump ret=1")
            self.assertEqual(host.call("m1", "bump"), "ok call m1 bump ret=2")
            self.assertEqual(host.call("m1", "entry"), "ok call m1 entry ret=3")
        finally:
            host.stop()



if __name__ == "__main__":
    unittest.main()
