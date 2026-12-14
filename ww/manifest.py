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
    entry = f"{DEFAULT_IDENTITY} {pub.read_text().strip()}\n"
    existing = signers.read_text() if signers.exists() else ""
    if entry.strip() not in existing:
        signers.write_text(existing + ("" if not existing or existing.endswith("\n") else "\n") + entry)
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


PACK_EXCLUDE = {"manifest.json", "manifest.json.sig"}


def merkle_root(leaves: list[str]) -> str:
    """sha256 binary Merkle root over sorted hex leaf digests."""
    import hashlib

    if not leaves:
        return hashlib.sha256(b"").hexdigest()
    level = [bytes.fromhex(h) for h in sorted(leaves)]
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [hashlib.sha256(level[i] + level[i + 1]).digest() for i in range(0, len(level), 2)]
    return level[0].hex()


def pack_files(run_dir: Path) -> dict[str, str]:
    """Hash every raw evidence file in a run directory (manifest/signature excluded)."""
    run_dir = Path(run_dir)
    files: dict[str, str] = {}
    for path in sorted(run_dir.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(run_dir).as_posix()
        if rel in PACK_EXCLUDE or rel.startswith("manifest.json."):
            continue
        files[rel] = sha256_file(path)
    return files


def pack_binding(run_dir: Path) -> dict[str, Any]:
    files = pack_files(run_dir)
    return {"merkle_root": merkle_root(list(files.values())), "files": files}


def verify_pack(manifest: dict[str, Any], run_dir: Path) -> list[str]:
    """Return pack-binding errors: missing, modified or unbound evidence files."""
    pack = manifest.get("pack") or {}
    declared = pack.get("files") or {}
    if not declared:
        return ["manifest has no pack binding"]
    actual = pack_files(run_dir)
    errors = [f"missing: {name}" for name in declared if name not in actual]
    errors += [f"modified: {name}" for name, digest in declared.items() if name in actual and actual[name] != digest]
    errors += [f"unbound: {name}" for name in actual if name not in declared]
    if merkle_root(list(declared.values())) != pack.get("merkle_root"):
        errors.append("merkle root mismatch")
    return errors


def have_ssh_keygen() -> bool:
    return shutil.which("ssh-keygen") is not None
