#!/usr/bin/env python3
"""T1-T6 regression harness for the oracle truth layer.

Uses a fake toolchain (minigcc/ld/cvm) so it exercises ww_launch's event
handling, not the real compiler. Run: python3 tests/t_ww.py
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAUNCHER = ROOT / "build" / "bin" / "ww_launch"

TOKEN = "WW-CANARY-S01-A-0011aabb"
FIX_TOKEN = "WW-CANARY-S01-CEXEC-feed0001"

FAKE_CVM_C = r"""
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>
int main(void) {
    const char *mode = getenv("WW_FAKE_CVM");
    if (!mode || !strcmp(mode, "exit")) return 0;
    if (!strcmp(mode, "sleep")) { usleep(400000); return 0; }
    if (!strcmp(mode, "rwx")) {
        void *p = mmap(0, 1<<20, PROT_READ|PROT_WRITE, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0);
        if (p == MAP_FAILED) return 5;
        usleep(50000);
        if (mprotect(p, 1<<20, PROT_READ|PROT_EXEC)) return 6;
        usleep(400000);
        return 0;
    }
    return 3;
}
"""

BOF_GATE_C = f"""
static const char canary[] = "{TOKEN}";
int ww_bof_main(int argc, char **argv) {{
    volatile char c = canary[argc - 1];
    return c == 'W' ? 0 : 1;
}}
"""

BOF_DATA_C = """
static volatile long v = 7;
int ww_bof_main(int argc, char **argv) {
    v = 9;
    return v == 9 ? 0 : 1;
}
"""

EXEC_FIXTURE_C = f"""
static char gate;
static char msg[] = "{FIX_TOKEN}\\n";
void _start(void) {{
    __asm__ volatile("syscall" :: "a"(0), "D"(0), "S"(&gate), "d"(1) : "memory");
    long n = 0;
    while (msg[n]) n++;
    __asm__ volatile("syscall" :: "a"(1), "D"(1), "S"(msg), "d"(n) : "memory");
    __asm__ volatile("syscall" :: "a"(60), "D"(0) : "memory");
    for (;;) {{}}
}}
"""


def write_exe(path: Path, text: str) -> None:
    path.write_text(text)
    path.chmod(0o755)


def build_fixtures(work: Path) -> None:
    write_exe(
        work / "fake_minigcc",
        "#!/usr/bin/env python3\nimport sys\nsys.stdout.buffer.write(open(sys.argv[1], 'rb').read())\n",
    )
    write_exe(
        work / "fake_ld",
        """#!/usr/bin/env python3
import os, sys
args = sys.argv[1:]
fmt, out, i = 'cvm', None, 0
while i < len(args):
    if args[i] == '-f': fmt = args[i + 1]; i += 2
    elif args[i] == '-o': out = args[i + 1]; i += 2
    else: i += 1
src = os.environ['WW_FAKE_CVM_FIXTURE' if fmt == 'cvm' else 'WW_FAKE_ELF_FIXTURE']
open(out, 'wb').write(open(src, 'rb').read())
""",
    )
    (work / "fake_cvm.c").write_text(FAKE_CVM_C)
    subprocess.run(["cc", "-O1", "-o", str(work / "fake_cvm"), str(work / "fake_cvm.c")], check=True)
    (work / "exec_fixture.c").write_text(EXEC_FIXTURE_C)
    subprocess.run(
        ["cc", "-nostdlib", "-no-pie", "-static", "-O1", "-o", str(work / "exec_fixture"),
         str(work / "exec_fixture.c")],
        check=True,
    )
    (work / "cvm_fixture").write_bytes(b"CVM\x04" + b"\x00" * 60)
    for name, src in (("bof_gate", BOF_GATE_C), ("bof_data", BOF_DATA_C)):
        (work / f"{name}.c").write_text(src)
        subprocess.run(
            ["cc", "-c", "-fPIC", "-nostdlib", "-fno-stack-protector", "-O1",
             "-o", str(work / f"{name}.o"), str(work / f"{name}.c")],
            check=True,
        )


class Harness:
    def __init__(self) -> None:
        self.work = Path(tempfile.mkdtemp(prefix="t_ww_"))
        build_fixtures(self.work)
        self.results: list[tuple[str, str, str]] = []

    def cleanup(self) -> None:
        shutil.rmtree(self.work, ignore_errors=True)

    def run(
        self,
        tag: str,
        profile: str = "A",
        c_mode: str = "exec",
        source: bytes | None = None,
        cvm: Path | None = None,
        fake_cvm: str = "exit",
        bof: Path | None = None,
    ) -> tuple[subprocess.CompletedProcess, list[dict], int]:
        outdir = self.work / tag
        outdir.mkdir(exist_ok=True)
        src = outdir / "payload.c"
        src.write_bytes(source if source is not None else f'static char gate;\nstatic char *msg = "{TOKEN}\\n";\n'.encode())
        events = outdir / "events.jsonl"
        env = dict(os.environ)
        env.update(
            {
                "WW_FAKE_CVM": fake_cvm,
                "WW_FAKE_CVM_FIXTURE": str(self.work / "cvm_fixture"),
                "WW_FAKE_ELF_FIXTURE": str(self.work / "exec_fixture" if tag == "T4" else self.work / "cvm_fixture"),
            }
        )
        if bof is not None:
            cmd = [
                str(LAUNCHER), "--bof", str(bof),
                "--events", str(events), "--dump-dir", str(outdir / "dump"),
            ]
        else:
            cmd = [
                str(LAUNCHER), "--source", str(src),
                "--minigcc", str(self.work / "fake_minigcc"),
                "--ld", str(self.work / "fake_ld"),
                "--cvm", str(cvm or self.work / "fake_cvm"),
                "--profile", profile, "--c-mode", c_mode,
                "--events", str(events), "--dump-dir", str(outdir / "dump"),
            ]
        proc = subprocess.run(cmd, env=env, timeout=60, capture_output=True)
        parsed, bad = [], 0
        if events.exists():
            for line in events.read_text().splitlines():
                try:
                    parsed.append(json.loads(line))
                except json.JSONDecodeError:
                    bad += 1
        return proc, parsed, bad

    def check(self, name: str, cond: bool, detail: str = "") -> None:
        self.results.append((name, "PASS" if cond else "FAIL", detail))

    def t1_gate_lost(self) -> None:
        proc, events, _ = self.run("T1", fake_cvm="exit")
        types = [e["type"] for e in events]
        self.check(
            "T1 short-lived cvm: no SIGPIPE kill, gate.lost, profile.exit",
            proc.returncode == 0 and "gate.lost" in types and "profile.exit" in types,
            f"rc={proc.returncode} types={sorted(set(types))}",
        )

    def t2_regions(self) -> None:
        _, events, _ = self.run("T2", fake_cvm="sleep")
        regions = [e for e in events if e["type"] == "mem.region"]
        self.check("T2 live process yields mem.region", len(regions) > 0, f"regions={len(regions)}")

    def t3_json_escape(self) -> None:
        weird = self.work / 'weird"dir'
        weird.mkdir(exist_ok=True)
        cvm = weird / "cvm"
        shutil.copy(self.work / "fake_cvm", cvm)
        _, events, bad = self.run("T3", cvm=cvm, fake_cvm="sleep")
        paths = [e.get("path", "") for e in events if e["type"] == "mem.region"]
        self.check(
            "T3 quoted path: every JSONL line parses",
            bad == 0 and any('"' in p for p in paths),
            f"invalid={bad} quoted_region={any(chr(34) in p for p in paths)}",
        )

    def t4_et_exec_reflect(self) -> None:
        _, events, _ = self.run(
            "T4", profile="C", c_mode="reflect", source=f'static char *m = "{FIX_TOKEN}";\n'.encode()
        )
        exits = [e for e in events if e["type"] == "profile.exit"]
        self.check(
            "T4 ET_EXEC reflective load exits 0",
            bool(exits) and exits[-1].get("exit") == 0,
            f"exit={exits[-1] if exits else None}",
        )

    def t5_rw_to_rx(self) -> None:
        _, events, _ = self.run("T5", fake_cvm="rwx")
        by_addr: dict[str, list[str]] = {}
        for e in events:
            if e["type"] == "mem.region" and e.get("backed") == "anon":
                by_addr.setdefault(e["addr"], []).append(e["perms"])
        transition = [a for a, perms in by_addr.items() if any("w" in p for p in perms) and any("x" in p and "w" not in p for p in perms)]
        self.check("T5 RW -> RX observed as two region states", bool(transition), f"addrs={list(by_addr.values())[:4]}")

    def t6_canary_scan(self) -> None:
        source = b'/* WW-CANARY-bogus */ WW-CANARY-S01-A-0011aabb'
        _, events, _ = self.run("T6", source=source)
        ids = [e.get("id") for e in events if e["type"] == "canary"]
        self.check(
            "T6 first contract-valid canary wins at EOF",
            ids == ["WW-CANARY-S01-A-0011aabb"],
            f"ids={ids}",
        )

    def t7_bof_gate_phase(self) -> None:
        _, events, _ = self.run("T7", bof=self.work / "bof_gate.o")
        anon_rx = [
            e for e in events
            if e["type"] == "mem.region" and e.get("backed") == "anon" and "x" in e.get("perms", "")
        ]
        canary_hits = [e for e in events if e["type"] == "canary.hit"]
        self.check(
            "T7 BOF gate phase: mapped BOF visible while gated",
            len(anon_rx) >= 1 and len(canary_hits) >= 1,
            f"anon_rx={len(anon_rx)} canary_hits={len(canary_hits)}",
        )

    def t8_bof_data_write(self) -> None:
        _, events, _ = self.run("T8", bof=self.work / "bof_data.o")
        exits = [e for e in events if e["type"] == "profile.exit"]
        self.check(
            "T8 BOF .data on its own page (writable after RX flip)",
            bool(exits) and exits[-1].get("exit") == 0,
            f"exit={exits[-1] if exits else None}",
        )

    def t9_canary_contract(self) -> None:
        source = (
            b"/* WW-CANARY-0011aabb */ /* WW-CANARY-s01-A-0011aabb */ "
            b"WW-CANARY-S01-A-0011aabb"
        )
        _, events, _ = self.run("T9", source=source)
        ids = [e.get("id") for e in events if e["type"] == "canary"]
        rejected = [e for e in events if e["type"] == "canary.rejected"]
        self.check(
            "T9 canary contract: valid wins, invalid candidates rejected",
            ids == ["WW-CANARY-S01-A-0011aabb"] and len(rejected) == 2,
            f"ids={ids} rejected={len(rejected)}",
        )

    def t10_sample_mode(self) -> None:
        nap = self.work / "nap.sh"
        nap.write_text("#!/bin/sh\nsleep 0.5\n")
        nap.chmod(0o755)
        outdir = self.work / "T10"
        outdir.mkdir(exist_ok=True)
        events_path = outdir / "events.jsonl"
        proc = subprocess.run(
            [str(LAUNCHER), "--sample-exec", str(nap), "--sample-ms", "300",
             "--events", str(events_path), "--dump-dir", str(outdir / "dump")],
            timeout=30,
            capture_output=True,
        )
        parsed = [json.loads(line) for line in events_path.read_text().splitlines()]
        types = [e["type"] for e in parsed]
        regions = [e for e in parsed if e["type"] == "mem.region"]
        self.check(
            "T10 benign sampler: profile N, regions captured, clean exit",
            proc.returncode == 0
            and any(e.get("profile") == "N" for e in parsed if e["type"] == "profile")
            and len(regions) > 0
            and "profile.exit" in types,
            f"rc={proc.returncode} types={sorted(set(types))} regions={len(regions)}",
        )

    def report(self) -> int:
        failed = 0
        for name, status, detail in self.results:
            print(f"{status} {name}" + (f" [{detail}]" if status != "PASS" and detail else ""))
            failed += status == "FAIL"
        print(f"\n{len(self.results) - failed}/{len(self.results)} passed")
        return 1 if failed else 0


def main() -> int:
    if not LAUNCHER.exists():
        print("SKIP: build/bin/ww_launch not built (run make)")
        return 0
    h = Harness()
    try:
        h.t1_gate_lost()
        h.t2_regions()
        h.t3_json_escape()
        h.t4_et_exec_reflect()
        h.t5_rw_to_rx()
        h.t6_canary_scan()
        h.t7_bof_gate_phase()
        h.t8_bof_data_write()
        h.t9_canary_contract()
        h.t10_sample_mode()
        return h.report()
    finally:
        h.cleanup()


if __name__ == "__main__":
    sys.exit(main())
