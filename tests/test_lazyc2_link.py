import base64
import os
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ww import lazyc2_link


class LazyC2LinkTests(unittest.TestCase):
    def test_envelope_roundtrip(self):
        key = os.urandom(32)
        data = b'{"client":"ww-S01-A","output":"ok"}'
        body = lazyc2_link.encrypt(data, key)
        self.assertEqual(lazyc2_link.decrypt(body, key), data)

    def test_envelope_matches_lazyc2_wire_format(self):
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

        try:
            from cryptography.hazmat.decrepit.ciphers.modes import CFB
        except ImportError:
            from cryptography.hazmat.primitives.ciphers.modes import CFB

        key = os.urandom(32)
        data = b"oracle manifest summary"
        body = lazyc2_link.encrypt(data, key)
        raw = base64.b64decode(body)
        iv, ct = raw[:16], raw[16:]
        dec = Cipher(algorithms.AES(key), CFB(iv)).decryptor()
        self.assertEqual(dec.update(ct) + dec.finalize(), data)

    def test_key_loading(self):
        key = os.urandom(32)
        path = Path("/tmp/opencode/ww-test-key.aes")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(key)
        self.assertEqual(lazyc2_link.load_key(path), key)


if __name__ == "__main__":
    unittest.main()


class MockLazyC2ServerTests(unittest.TestCase):
    def test_report_reaches_lazyc2_wire_protocol(self):
        import http.server
        import json
        import threading

        key = os.urandom(32)
        received = {}

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                body = self.rfile.read(int(self.headers["Content-Length"]))
                received["path"] = self.path
                received["plain"] = json.loads(lazyc2_link.decrypt(body, key))
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"ok")

            def log_message(self, *args):
                pass

        srv = http.server.HTTPServer(("127.0.0.1", 0), Handler)
        t = threading.Thread(target=srv.handle_request, daemon=True)
        t.start()
        link = lazyc2_link.LazyC2Link(f"http://127.0.0.1:{srv.server_port}", "ww-S01-A", key=key)
        link.report("whitewraith:S01:A", "canary ok")
        t.join(timeout=5)
        srv.server_close()
        self.assertEqual(received["path"], "/command/ww-S01-A")
        for field in ("client", "command", "output", "pid", "hostname", "ips", "user",
                      "discovered_ips", "result_portscan", "result_pwd"):
            self.assertIn(field, received["plain"], field)
        self.assertEqual(received["plain"]["client"], "ww-S01-A")
