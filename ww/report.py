"""Differential coverage matrix across the three execution profiles."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from . import runner

SIGNALS = [
    "anon_exec_regions",
    "anon_rwx_regions",
    "memfd_exec_regions",
    "elf_magic_non_vdso",
    "cvm_magic",
    "canary_in_memory",
    "mprotect_exec",
    "exec_from_memfd",
    "proc_execs",
]


def _is_vdso(ev_by_addr: dict[str, dict], addr: str) -> bool:
    region = ev_by_addr.get(addr)
    return bool(region and region.get("path", "").startswith(("[vdso]", "[vsyscall]")))


def signals(man: dict) -> dict[str, Any]:
    events = man.get("events", [])
    regions = {e["addr"]: e for e in events if e.get("type") == "mem.region" and e.get("addr")}
    magic_addrs = {e.get("addr") for e in events if e.get("type") == "mem.magic"}
    sig: dict[str, Any] = {
        "profile": man.get("profile"),
        "profile_kind": man.get("profile_kind"),
        "tasking_mode": (man.get("tasking") or {}).get("mode"),
        "anon_exec_regions": 0,
        "anon_rwx_regions": 0,
        "memfd_exec_regions": 0,
        "elf_magic_non_vdso": 0,
        "cvm_magic": 0,
        "canary_in_memory": 0,
        "mprotect_exec": 0,
        "exec_from_memfd": 0,
        "proc_execs": [],
    }
    for ev in events:
        t = ev.get("type")
        if t == "mem.region":
            if ev.get("path", "").startswith(("[vdso]", "[vsyscall]", "[vvar]")):
                continue
            if ev.get("backed") == "anon" and "x" in ev.get("perms", ""):
                sig["anon_exec_regions"] += 1
                if "w" in ev.get("perms", ""):
                    sig["anon_rwx_regions"] += 1
            if ev.get("backed") == "memfd" and "x" in ev.get("perms", ""):
                sig["memfd_exec_regions"] += 1
        elif t == "mem.magic":
            if ev.get("kind") == "elf" and not _is_vdso(regions, ev.get("addr", "")):
                sig["elf_magic_non_vdso"] += 1
            elif ev.get("kind") == "cvm":
                sig["cvm_magic"] += 1
        elif t == "canary.hit":
            region = regions.get(ev.get("addr", ""), {})
            if ev.get("addr") in magic_addrs or "x" in ev.get("perms", "") or region.get("backed") == "memfd":
                sig["canary_in_memory"] += 1
        elif t == "mem.mprotect" and "EXEC" in ev.get("prot", ""):
            sig["mprotect_exec"] += 1
        elif t == "proc.exec":
            path = ev.get("path", "")
            short = path.rsplit("/", 1)[-1] or path
            if short and short not in sig["proc_execs"]:
                sig["proc_execs"].append(short)
            if "/memfd:" in path or "/memfd:" in ev.get("fd_path", ""):
                sig["exec_from_memfd"] += 1
    return sig


def matrix(run_dir: Path) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for p in runner.manifests_in(run_dir):
        man = json.loads(p.read_text())
        label = man["profile"] if man["profile"] != "C" else ("C-exec" if man["profile_kind"] == "elf-exec" else "C-reflect")
        out[label] = signals(man)
    return out


def to_markdown(m: dict[str, dict[str, Any]]) -> str:
    profiles = list(m.keys())
    lines = ["| signal | " + " | ".join(profiles) + " |", "|---|" + "---|" * len(profiles)]
    for sig in SIGNALS:
        row = []
        for p in profiles:
            v = m[p].get(sig)
            if isinstance(v, list):
                v = ", ".join(v) if v else "-"
            row.append(str(v))
        lines.append(f"| {sig} | " + " | ".join(row) + " |")
    return "\n".join(lines) + "\n"
