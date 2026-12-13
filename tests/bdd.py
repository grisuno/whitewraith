"""Minimal stdlib BDD runner: Gherkin features + regex step registry.

No external framework: the repo is stdlib-first (see CLAUDE.md).
"""

from __future__ import annotations

import os
import random
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from oracle import canary  # noqa: E402
from ww import tasking  # noqa: E402

STEPS: list[tuple[re.Pattern, object]] = []
CTX: dict = {}


def step(pattern: str):
    def deco(fn):
        STEPS.append((re.compile("^" + pattern + "$"), fn))
        return fn

    return deco


def find_step(text: str):
    for pattern, fn in STEPS:
        m = pattern.match(text)
        if m:
            return fn, m.groups()
    return None, ()


# ---- steps ----

@step(r"a (\d+)-byte binary payload")
def _payload(n):
    rng = random.Random(int(n))
    CTX["payload"] = bytes(rng.choice(b"abcdefgh \n") for _ in range(int(n)))


@step(r"I pack it as a WWT1 frame with mode (\w+)")
def _pack(mode):
    CTX["frame"] = tasking.pack(CTX["payload"], tasking.MODE_NAMES[mode])


@step(r"I pack it as a WWT1 frame with mode (\w+) without a key")
def _pack_nokey(mode):
    try:
        tasking.pack(CTX["payload"], tasking.MODE_NAMES[mode], None)
        CTX["error"] = None
    except ValueError as exc:
        CTX["error"] = exc


@step(r"unpacking the frame returns the same payload")
def _unpack_same():
    assert tasking.unpack(CTX["frame"]) == CTX["payload"]


@step(r"packing fails with a key error")
def _pack_failed():
    assert CTX.get("error") is not None
    assert "key" in str(CTX["error"]).lower()


@step(r"a valid tasking frame")
def _valid_frame():
    CTX["frame"] = tasking.pack(b"whitewraith" * 10)


@step(r"I remove the last (\d+) bytes")
def _truncate(n):
    CTX["frame"] = CTX["frame"][: -int(n)]


@step(r"unpacking fails")
def _unpack_fails():
    try:
        tasking.unpack(CTX["frame"])
    except ValueError:
        return
    raise AssertionError("unpack unexpectedly succeeded")


@step(r"I generate a canary for scenario (\w+) profile (\w+)")
def _gen_canary(scenario, profile):
    CTX["canary"] = canary.new_canary(scenario, profile)


@step(r"it matches the frozen contract")
def _canary_ok():
    assert canary.validate(CTX["canary"]), CTX["canary"]


@step(r"the canary candidate \"([^\"]+)\"")
def _candidate(value):
    CTX["candidate"] = value


@step(r"the contract rejects it")
def _canary_rejected():
    assert not canary.validate(CTX["candidate"]), CTX["candidate"]


@step(r"the C toolchain is built")
def _toolchain():
    if not all((ROOT / "build" / "bin" / t).exists() for t in ("ww_host", "minigcc", "ld")):
        raise unittest.SkipTest("toolchain not built")


@step(r"the C core is built")
def _core():
    if not (ROOT / "build" / "bin" / "ww_launch").exists():
        raise unittest.SkipTest("C core not built")


@step(r"the C core rejects unknown options")
def _unknown_opt():
    proc = subprocess.run(
        [str(ROOT / "build" / "bin" / "ww_launch"), "--nonsense", "x"],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 2, proc.returncode
    assert "unknown option" in proc.stderr, proc.stderr


# ---- runner ----

def run_feature(path: Path) -> tuple[int, int, int]:
    lines = path.read_text().splitlines()
    passed = failed = skipped = 0
    scenario = None
    steps: list[str] = []

    def flush():
        nonlocal passed, failed, skipped, scenario, steps
        if scenario is None:
            return
        print(f"  Scenario: {scenario}")
        for text in steps:
            fn, groups = find_step(text)
            if fn is None:
                print(f"    FAIL undefined step: {text}")
                failed += 1
                break
            try:
                fn(*groups)
                print(f"    PASS {text}")
            except unittest.SkipTest as exc:
                print(f"    SKIP {text} ({exc})")
                skipped += 1
                break
            except Exception as exc:  # noqa: BLE001
                print(f"    FAIL {text}: {exc}")
                failed += 1
                break
        else:
            passed += 1
        scenario = None
        steps = []

    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("Feature:"):
            print(line)
        elif line.startswith("Scenario"):
            flush()
            scenario = line
        elif re.match(r"^(Given|When|Then|And) ", line):
            steps.append(re.sub(r"^(Given|When|Then|And) ", "", line))
    flush()
    return passed, failed, skipped


def main() -> int:
    features = sorted((Path(__file__).parent / "features").glob("*.feature"))
    if not features:
        print("no features found")
        return 1
    passed = failed = skipped = 0
    for f in features:
        p, x, k = run_feature(f)
        passed += p
        failed += x
        skipped += k
    print(f"\nBDD: {passed} passed, {failed} failed, {skipped} skipped")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
