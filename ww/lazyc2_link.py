"""lazyc2 protocol client: AES-256-CFB envelope, /command/{id} GET poll and POST report.

Wire format matches LazyOwn's lazyc2.py:
  body = base64( IV(16) || AES-256-CFB(key, IV, plaintext) )
  optional header X-Signature = HMAC-SHA256(rat_key, raw_body).hexdigest()
  (GET polls sign the empty body, so that signature is static per rat key)
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import socket
import ssl
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

DEFAULT_KEY = Path.home() / "LazyOwn" / "sessions" / "key.aes"


def _cfb():
    try:
        from cryptography.hazmat.decrepit.ciphers.modes import CFB
    except ImportError:
        from cryptography.hazmat.primitives.ciphers.modes import CFB
    return CFB


def encrypt(data: bytes, key: bytes) -> bytes:
    iv = os.urandom(16)
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

    encryptor = Cipher(algorithms.AES(key), _cfb()(iv)).encryptor()
    return base64.b64encode(iv + encryptor.update(data) + encryptor.finalize())


def decrypt(body: bytes, key: bytes) -> bytes:
    raw = base64.b64decode(body)
    iv, ct = raw[:16], raw[16:]
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

    decryptor = Cipher(algorithms.AES(key), _cfb()(iv)).decryptor()
    return decryptor.update(ct) + decryptor.finalize()


def load_key(path: Path | str | None = None) -> bytes:
    env = os.environ.get("WW_LAZYC2_KEY")
    if env:
        return bytes.fromhex(env)
    p = Path(path).expanduser() if path else DEFAULT_KEY
    data = p.read_bytes()
    if len(data) != 32:
        raise ValueError(f"AES key at {p} must be 32 bytes, got {len(data)}")
    return data


VAULT_MARKER = "TEFaWU9XTl9WQVVMVF9WMTo="


def _is_sealed(value: str) -> bool:
    return value.startswith(VAULT_MARKER) or value.startswith("LAZYOWN_VAULT_V1")


def _load_payload_rat_key(path: Path) -> str | None:
    """Resolve rat_key through LazyOwn's load_payload (vault + env overrides).

    The vault resolves relative to the LazyOwn checkout, so it runs in a
    subprocess with cwd set there - exactly the environment lazyc2.py has.
    """
    code = (
        "import json,sys;"
        "from core.config import load_payload;"
        "print(load_payload(sys.argv[1]).get('rat_key',''))"
    )
    try:
        import subprocess
        import sys

        proc = subprocess.run(
            [sys.executable, "-c", code, str(path)],
            cwd=str(path.parent),
            capture_output=True,
            text=True,
            timeout=30,
        )
        if proc.returncode == 0:
            value = proc.stdout.strip()
            if value and not _is_sealed(value):
                return value
    except Exception:
        pass
    return None


def load_rat_key(spec: str | None) -> str | None:
    """Resolve a rat key: literal, @payload.json, or WW_LAZYC2_RAT_KEY.

    @payload.json goes through LazyOwn's own ``core.config.load_payload`` when
    the checkout is importable, so vault-sealed values and environment
    overrides resolve exactly as the C2 server sees them.
    """
    if not spec:
        return os.environ.get("WW_LAZYC2_RAT_KEY")
    if spec.startswith("@"):
        path = Path(spec[1:]).expanduser().resolve()
        value = _load_payload_rat_key(path)
        if value:
            return value
        raw = str(json.loads(path.read_text()).get("rat_key") or "")
        if _is_sealed(raw):
            raise ValueError(
                f"rat_key in {path} is vault-sealed and could not be unsealed; "
                "run from the LazyOwn checkout or pass the unsealed key literally"
            )
        return raw
    return spec


def _local_ips() -> str:
    ips = []
    try:
        host = socket.gethostname()
        for info in socket.getaddrinfo(host, None):
            ip = info[4][0]
            if ip not in ips and not ip.startswith("127."):
                ips.append(ip)
    except OSError:
        pass
    return ",".join(ips)


class LazyC2Link:
    def __init__(
        self,
        url: str,
        client_id: str,
        key: bytes | None = None,
        key_path: Path | str | None = None,
        rat_key: str | None = None,
        verify_tls: bool = False,
        timeout: float = 10.0,
    ) -> None:
        self.url = url.rstrip("/")
        self.client_id = client_id
        self.key = key or load_key(key_path)
        self.rat_key = load_rat_key(rat_key)
        self.timeout = timeout
        self.ctx = ssl.create_default_context()
        if not verify_tls:
            self.ctx.check_hostname = False
            self.ctx.verify_mode = ssl.CERT_NONE

    def _request(self, path: str, body: bytes | None = None, method: str = "GET") -> bytes:
        url = f"{self.url}{path}"
        req = urllib.request.Request(url, data=body, method=method)
        req.add_header("Content-Type", "application/octet-stream")
        if self.rat_key:
            raw = body if body is not None else b""
            req.add_header(
                "X-Signature", hmac.new(self.rat_key.encode(), raw, hashlib.sha256).hexdigest()
            )
        with urllib.request.urlopen(req, timeout=self.timeout, context=self.ctx) as resp:
            return resp.read()

    def poll(self) -> bytes | None:
        """Fetch and decrypt the next queued command, if any."""
        body = self._request(f"/command/{urllib.parse.quote(self.client_id)}")
        if not body.strip():
            return None
        try:
            return decrypt(body.strip(), self.key)
        except Exception:
            return None

    def report(self, command: str, output: str, extra: dict[str, Any] | None = None) -> bytes:
        """Send one report through the classic beacon channel."""
        payload: dict[str, Any] = {
            "client": self.client_id,
            "command": command,
            "output": output,
            "pid": os.getpid(),
            "hostname": socket.gethostname(),
            "ips": _local_ips(),
            "user": os.environ.get("USER", ""),
            "discovered_ips": "",
            "result_portscan": "",
            "result_pwd": "",
        }
        if extra:
            payload.update(extra)
        body = encrypt(json.dumps(payload).encode(), self.key)
        return self._request(f"/command/{urllib.parse.quote(self.client_id)}", body=body, method="POST")

    def report_manifest(self, manifest_path: Path, command: str = "whitewraith:oracle") -> bytes:
        manifest = json.loads(Path(manifest_path).read_text())
        summary = {
            "run_id": manifest.get("run_id"),
            "scenario": manifest.get("scenario"),
            "profile": manifest.get("profile"),
            "events": len(manifest.get("events", [])),
            "canaries": [c.get("id") for c in manifest.get("canaries", [])],
            "expected_detections": manifest.get("expected_detections", []),
        }
        return self.report(command, json.dumps(summary), {"manifest": summary})
