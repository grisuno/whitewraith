"""Mutation testing: a mutant that survives means the tests are weak.

Each mutant mutates one source file, runs a focused test command and expects
the command to FAIL. Surviving mutants make this script exit 1.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

MUTANTS = [
    {
        "name": "lzss-encoder-copy-length",
        "file": "ww/tasking.py",
        "old": "w.bit((y - 2) & mask)",
        "new": "w.bit((y - 1) & mask)",
        "run": ["python3", "-m", "unittest", "tests.test_tasking"],
    },
    {
        "name": "lzss-decoder-copy-length",
        "file": "ww/tasking.py",
        "old": "for k in range(j + 2):",
        "new": "for k in range(j + 1):",
        "run": ["python3", "-m", "unittest", "tests.test_tasking"],
    },
    {
        "name": "canary-nonce-length",
        "file": "oracle/canary.py",
        "old": "[0-9a-f]{8}",
        "new": "[0-9a-f]{7}",
        "run": ["python3", "-m", "unittest", "tests.test_canary"],
    },
    {
        "name": "collector-memfd-backing",
        "file": "ww/collector.py",
        "old": '    if "memfd:" in fd:\n        return "memfd"',
        "new": '    if "memfd:" in fd:\n        return "file"',
        "run": ["python3", "-m", "unittest", "tests.test_collector"],
    },
    {
        "name": "report-vdso-filter",
        "file": "ww/report.py",
        "old": '            if ev.get("path", "").startswith(("[vdso]", "[vsyscall]", "[vvar]")):\n                continue',
        "new": "            if False:\n                continue",
        "run": ["python3", "-m", "unittest", "tests.test_report"],
    },
    {
        "name": "bof-exec-page-isolation",
        "file": "core/ww_loader.c",
        "old": "        off += sh[i].sh_size;\n        if (sh[i].sh_flags & SHF_EXECINSTR)\n            off = (off + 0xfff) & ~(size_t)0xfff;",
        "new": "        off += sh[i].sh_size;",
        "build": ["make", "-s"],
        "run": ["python3", "tests/t_ww.py"],
    },
    {
        "name": "canary-nonce-check-c",
        "file": "core/ww_launch.c",
        "old": "    p += 8;\n    return *p == 0;",
        "new": "    p += 7;\n    return *p == 0;",
        "build": ["make", "-s"],
        "run": ["python3", "-m", "unittest", "tests.test_canary"],
    },
]


def clear_pycache() -> None:
    for cache in ROOT.rglob("__pycache__"):
        if ".git" in cache.parts:
            continue
        for f in cache.glob("*.pyc"):
            f.unlink(missing_ok=True)


def run(cmd: list[str]) -> int:
    env = dict(subprocess.os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, env=env).returncode


def main() -> int:
    survived = []
    for m in MUTANTS:
        path = ROOT / m["file"]
        original = path.read_text()
        if m["old"] not in original:
            print(f"ERROR {m['name']}: anchor not found in {m['file']}")
            survived.append(m["name"] + " (anchor missing)")
            continue
        path.write_text(original.replace(m["old"], m["new"], 1))
        clear_pycache()
        try:
            if m.get("build"):
                run(m["build"])
            rc = run(m["run"])
        finally:
            path.write_text(original)
            clear_pycache()
            if m.get("build"):
                run(m["build"])
        if rc == 0:
            survived.append(m["name"])
            print(f"SURVIVED {m['name']}: tests passed on a mutant (weak tests)")
        else:
            print(f"KILLED   {m['name']}")
    print(f"\n{len(MUTANTS) - len(survived)}/{len(MUTANTS)} mutants killed")
    return 1 if survived else 0


if __name__ == "__main__":
    sys.exit(main())
