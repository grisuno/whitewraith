"""Canary contract helpers. Frozen in P0: see CONTRACT.md."""

from __future__ import annotations

import re
import secrets

PREFIX = "WW-CANARY-"
TOKEN_RE = re.compile(r"WW-CANARY-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*")
CONTRACT_RE = re.compile(r"^WW-CANARY-[A-Z0-9]+-[A-Z0-9]+-[0-9a-f]{8}$")


def new_canary(scenario: str, profile: str, nonce: str | None = None) -> str:
    """Build one canary token: WW-CANARY-<scenario>-<profile>-<nonce8>."""
    nonce = nonce or secrets.token_hex(4)
    return f"{PREFIX}{scenario.upper()}-{profile.upper()}-{nonce}"


def extract(text: str) -> list[str]:
    """Return every canary-looking token in text, deduplicated, in order."""
    seen: list[str] = []
    for m in TOKEN_RE.finditer(text):
        tok = m.group(0).rstrip("-")
        if tok not in seen:
            seen.append(tok)
    return seen


def validate(token: str) -> bool:
    """Check the frozen contract shape (uppercase scenario/profile, hex nonce)."""
    return bool(CONTRACT_RE.match(token))
