"""Oracle manifest: build, validate, sign and verify with ssh-keygen (ed25519)."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

SCHEMA_ID = "whitewraith.oracle/v1"
SCHEMA_PATH = Path(__file__).resolve().parent.parent / "oracle" / "schema" / "v1.json"
SIGN_NAMESPACE = "whitewraith-manifest"
DEFAULT_IDENTITY = "ww@lab"


def load_schema() -> dict[str, Any]:
    return json.loads(SCHEMA_PATH.read_text())


def validate(manifest: dict[str, Any]) -> list[str]:
    """Return a list of schema errors (empty when valid)."""
    try:
        import jsonschema
    except ImportError:
        return [] if manifest.get("schema") == SCHEMA_ID else ["schema id mismatch"]
    validator = jsonschema.Draft202012Validator(load_schema())
    return [f"{'/'.join(str(p) for p in e.path)}: {e.message}" for e in validator.iter_errors(manifest)]


def write(manifest: dict[str, Any], path: Path) -> Path:
    errors = validate(manifest)
    if errors:
        raise ValueError("invalid manifest: " + "; ".join(errors))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    return path


def keygen(key_path: Path) -> dict[str, str]:
    """Create an ed25519 signing key plus an allowed_signers file (idempotent)."""
    key_path = key_path.expanduser()
    key_path.parent.mkdir(parents=True, exist_ok=True)
    if not key_path.exists():
        subprocess.run(
            ["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", DEFAULT_IDENTITY, "-f", str(key_path)],
            check=True,
        )
    pub = key_path.with_suffix(key_path.suffix + ".pub")
    if not pub.exists():
        pub = Path(str(key_path) + ".pub")
    signers = key_path.parent / "allowed_signers"
    if not signers.exists():
        signers.write_text(f"{DEFAULT_IDENTITY} {pub.read_text().strip()}\n")
    return {"key": str(key_path), "pub": str(pub), "allowed_signers": str(signers)}


def sign(path: Path, key_path: Path, namespace: str = SIGN_NAMESPACE) -> Path:
    """Detach-sign a manifest: produces <path>.sig next to it."""
    path = Path(path)
    key_path = Path(key_path).expanduser()
    sig = Path(str(path) + ".sig")
    if sig.exists():
        sig.unlink()
    with open(path, "rb") as fh:
        subprocess.run(
            ["ssh-keygen", "-Y", "sign", "-f", str(key_path), "-n", namespace, str(path)],
            stdin=fh,
            check=True,
            capture_output=True,
        )
    return sig


def verify(
    path: Path,
    allowed_signers: Path,
    identity: str = DEFAULT_IDENTITY,
    namespace: str = SIGN_NAMESPACE,
) -> bool:
    """Verify a detached signature against an allowed_signers file."""
    path = Path(path)
    sig = Path(str(path) + ".sig")
    if not sig.exists():
        return False
    with open(path, "rb") as fh:
        proc = subprocess.run(
            [
                "ssh-keygen", "-Y", "verify", "-f", str(allowed_signers),
                "-I", identity, "-n", namespace, "-s", str(sig),
            ],
            stdin=fh,
            capture_output=True,
            text=True,
        )
    return proc.returncode == 0


def sha256_file(path: Path) -> str:
    import hashlib

    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def have_ssh_keygen() -> bool:
    return shutil.which("ssh-keygen") is not None
