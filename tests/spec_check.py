"""SDD checks: the specs in docs/ and the schema must match the implementation."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from oracle import canary  # noqa: E402
from ww import manifest, tasking  # noqa: E402
from ww.runner import load_scenario  # noqa: E402

failures: list[str] = []


def check(name: str, cond: bool, detail: str = "") -> None:
    print(("PASS " if cond else "FAIL ") + name + (f" [{detail}]" if detail and not cond else ""))
    if not cond:
        failures.append(name)


def main() -> int:
    schema = json.loads((ROOT / "oracle" / "schema" / "v1.json").read_text())
    check("oracle schema id", schema.get("$id") == "https://whitewraith.local/oracle/v1.json")
    check("oracle schema has events", "events" in schema.get("properties", {}))
    check("oracle schema has canaries", "canaries" in schema.get("properties", {}))

    spec = (ROOT / "docs" / "spec" / "tasking.md").read_text()
    check("tasking magic documented", "WWT1" in spec and tasking.MAGIC == b"WWT1")
    check("tasking header size documented", str(tasking.HDR) in spec, str(tasking.HDR))
    check("tasking version documented", f"version = {tasking.VERSION}" in spec.lower())
    for name in ("lzss", "aes", "aes-lzss"):
        check(f"tasking mode documented: {name}", name in spec.lower())

    contract = (ROOT / "CONTRACT.md").read_text()
    documented = re.search(r"\^WW-CANARY-\[A-Z0-9\]\+-\[A-Z0-9\]\+-\[0-9a-f\]\{8\}\$", contract)
    check("canary regex documented in CONTRACT.md", bool(documented))
    sample = canary.new_canary("S01", "CEXEC", "deadbeef")
    check("canary implementation matches contract", canary.validate(sample), sample)
    check("canary sample is the documented shape", sample == "WW-CANARY-S01-CEXEC-deadbeef", sample)

    check("manifest.SCHEMA_ID is v1", manifest.SCHEMA_ID == "whitewraith.oracle/v1")
    check("schema $id points at v1", str(schema.get("$id", "")).endswith("/oracle/v1.json"))
    check("VERSION.json is a version file", "version" in json.loads((ROOT / "VERSION.json").read_text()))

    seen: set[str] = set()
    allowed = {"yara", "sigma", "suricata", "falco", "zeek", "capa", "volatility"}
    for path in sorted((ROOT / "scenarios").glob("*/scenario.yaml")):
        sc = load_scenario(path)
        check(f"scenario {path.parent.name}: unique id", sc.id not in seen, sc.id)
        seen.add(sc.id)
        if sc.kind == "compile":
            check(f"scenario {sc.id}: payload exists", sc.payload.exists(), str(sc.payload))
        else:
            check(f"scenario {sc.id}: host driver exists", bool(sc.driver and sc.driver.exists()))
        for profile, dets in sc.expected_detections.items():
            for det in dets:
                check(f"scenario {sc.id} {profile}: namespaced detection {det}", det.split(":")[0] in allowed)

    profiles_doc = (ROOT / "docs" / "spec" / "profiles.md").read_text()
    for name in ("cvm-interp", "cvm-jit", "elf-exec", "elf-reflect"):
        check(f"profile documented: {name}", name in profiles_doc)

    print(f"\n{len(failures)} spec failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
