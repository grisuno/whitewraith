"""Ground-truth collector: strace syscall trace + launcher memory events (+ optional pcap)."""

from __future__ import annotations

import json
import re
import subprocess
import time
from dataclasses import dataclass, field
from pathlib import Path

PROC_SYSCALLS = ["execve", "execveat", "mmap", "mprotect", "memfd_create", "unlink", "unlinkat", "clone", "clone3", "fork", "vfork", "openat"]

RE_PID = re.compile(r"^(\d+)\s+")
RE_EXECVE = re.compile(r'execve\("([^"]*)",\s*\[([^\]]*)\]')
RE_EXECVEAT = re.compile(r'execveat\((\d+)<([^>]*)>[^,]*,\s*"([^"]*)",\s*\[([^\]]*)\]')
RE_MMAP = re.compile(
    r"mmap\(([^,]+),\s*(\d+),\s*([^,]+),\s*([^,]+),\s*([^,]+),\s*[^)]*\)\s*=\s*(0x[0-9a-f]+)"
)
RE_MPROTECT = re.compile(r"mprotect\((0x[0-9a-f]+),\s*(\d+),\s*([^)]+)\)\s*=\s*0")
RE_MEMFD = re.compile(r'memfd_create\("([^"]*)"[^)]*\)\s*=\s*(\d+)')
RE_UNLINK = re.compile(r'unlink(?:at)?\((?:[^,]+,\s*)?"([^"]*)"[^)]*\)\s*=\s*0')
RE_CLONE = re.compile(r"(?:clone3?|fork|vfork)\([^)]*\)\s*=\s*(\d+)")
RE_OPENAT = re.compile(r'openat\([^,]+, "([^"]*)"[^)]*\)\s*=\s*(\d+)')


@dataclass
class CollectResult:
    launcher_events: list[dict] = field(default_factory=list)
    strace_events: list[dict] = field(default_factory=list)
    pcap_flows: list[dict] = field(default_factory=list)
    exit_code: int = 0
    trace_path: Path | None = None
    events_path: Path | None = None
    pcap_path: Path | None = None

    def merged(self) -> list[dict]:
        events = self.launcher_events + self.strace_events + self.pcap_flows
        return sorted(events, key=lambda e: (e.get("t_mono_ns", 0), e.get("type", "")))


def _backed_from_fd(fd: str) -> str:
    fd = fd.strip()
    if fd.startswith("-1"):
        return "anon"
    if "memfd:" in fd:
        return "memfd"
    if "<" in fd:
        return "file"
    return "anon"


def parse_strace(text: str, t0_ns: int, run_dir: Path | None = None) -> list[dict]:
    events: list[dict] = []
    for line in text.splitlines():
        m = RE_PID.match(line)
        if not m:
            continue
        pid = int(m.group(1))
        rest = line[m.end():]
        ts = 0
        tm = re.match(r"^(\d{10}\.\d+)\s+", rest)
        if tm:
            ts = max(0, int(float(tm.group(1)) * 1e9) - t0_ns)
            rest = rest[tm.end():]
        mm = RE_EXECVE.search(rest)
        if mm:
            argv = [a.strip().strip('"') for a in mm.group(2).split(",") if a.strip()]
            events.append({"t_mono_ns": ts, "type": "proc.exec", "pid": pid, "path": mm.group(1), "argv": argv})
            continue
        mm = RE_EXECVEAT.search(rest)
        if mm:
            argv = [a.strip().strip('"') for a in mm.group(4).split(",") if a.strip()]
            events.append(
                {
                    "t_mono_ns": ts,
                    "type": "proc.exec",
                    "pid": pid,
                    "path": mm.group(3) or mm.group(2),
                    "fd_path": mm.group(2),
                    "argv": argv,
                }
            )
            continue
        mm = RE_MMAP.search(rest)
        if mm:
            addr, length, prot, flags, fd, ret = mm.groups()
            if ret.startswith("0x") and flags.strip() != "PROT_NONE":
                events.append(
                    {
                        "t_mono_ns": ts,
                        "type": "mem.mmap",
                        "pid": pid,
                        "addr": ret,
                        "len": int(length),
                        "prot": prot.strip(),
                        "backed": _backed_from_fd(fd),
                    }
                )
            continue
        mm = RE_MPROTECT.search(rest)
        if mm:
            events.append(
                {
                    "t_mono_ns": ts,
                    "type": "mem.mprotect",
                    "pid": pid,
                    "addr": mm.group(1),
                    "len": int(mm.group(2)),
                    "prot": mm.group(3).strip(),
                }
            )
            continue
        mm = RE_MEMFD.search(rest)
        if mm:
            events.append({"t_mono_ns": ts, "type": "memfd.create", "pid": pid, "name": mm.group(1), "fd": int(mm.group(2))})
            continue
        mm = RE_UNLINK.search(rest)
        if mm:
            events.append({"t_mono_ns": ts, "type": "file.unlink", "pid": pid, "path": mm.group(1)})
            continue
        mm = RE_CLONE.search(rest)
        if mm and int(mm.group(1)) > 0:
            events.append({"t_mono_ns": ts, "type": "proc.clone", "pid": pid, "child": int(mm.group(1))})
            continue
        mm = RE_OPENAT.search(rest)
        if mm and (mm.group(1).startswith(str(run_dir)) or "memfd:" in mm.group(1)):
            events.append({"t_mono_ns": ts, "type": "file.open", "pid": pid, "path": mm.group(1)})
    return events


def _read_pcap(path: Path) -> list[dict]:
    flows: dict[str, dict] = {}
    data = path.read_bytes()
    if len(data) < 24:
        return []
    magic = data[:4]
    if magic in (b"\xd4\xc3\xb2\xa1", b"\x4d\x3c\xb2\xa1"):
        endian = "<"
    elif magic in (b"\xa1\xb2\xc3\xd4", b"\xa1\xb2\x3c\x4d"):
        endian = ">"
    else:
        return []
    import struct

    linktype = struct.unpack(endian + "I", data[20:24])[0]
    off = 24
    while off + 16 <= len(data):
        _ts, _tu, incl, _orig = struct.unpack(endian + "IIII", data[off : off + 16])
        off += 16
        pkt = data[off : off + incl]
        off += incl
        if linktype == 1 and len(pkt) >= 14:
            eth_type = int.from_bytes(pkt[12:14], "big")
            ip = pkt[14:]
        elif linktype == 113 and len(pkt) >= 16:
            eth_type = int.from_bytes(pkt[14:16], "big")
            ip = pkt[16:]
        elif linktype == 0 and len(pkt) >= 4:
            fam = int.from_bytes(pkt[:4], "little")
            eth_type = 0x0800 if fam == 2 else 0
            ip = pkt[4:]
        else:
            continue
        if eth_type != 0x0800 or len(ip) < 20:
            continue
        ihl = (ip[0] & 0x0F) * 4
        proto = ip[9]
        src = ".".join(str(b) for b in ip[12:16])
        dst = ".".join(str(b) for b in ip[16:20])
        total = int.from_bytes(ip[2:4], "big")
        l4 = ip[ihl:]
        if proto == 6 and len(l4) >= 20:
            sport = int.from_bytes(l4[0:2], "big")
            dport = int.from_bytes(l4[2:4], "big")
            key = f"{src}:{sport}->{dst}:{dport}/tcp"
        elif proto == 17 and len(l4) >= 8:
            sport = int.from_bytes(l4[0:2], "big")
            dport = int.from_bytes(l4[2:4], "big")
            key = f"{src}:{sport}->{dst}:{dport}/udp"
        else:
            key = f"{src}->{dst}/ip{proto}"
        flow = flows.setdefault(
            key,
            {"t_mono_ns": 0, "type": "net.flow", "five_tuple": key, "bytes_in": 0, "bytes_out": 0, "ja4": None},
        )
        flow["bytes_out"] += total
    return list(flows.values())


def run(
    cmd: list[str],
    outdir: Path,
    capture: bool = False,
    iface: str = "lo",
    timeout: int = 180,
    env: dict | None = None,
) -> CollectResult:
    """Run the launcher under strace and collect every observable event."""
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    trace_path = outdir / "strace.log"
    events_path = outdir / "launcher_events.jsonl"
    pcap_path = outdir / "capture.pcap" if capture else None
    strace_cmd = [
        "strace", "-f", "-qq", "-y", "-ttt", "-s", "256",
        "-e", "trace=" + ",".join(PROC_SYSCALLS),
        "-o", str(trace_path), "--",
    ] + cmd
    tcpdump = None
    if capture:
        tcpdump = subprocess.Popen(
            ["tcpdump", "-i", iface, "-w", str(pcap_path), "-U", "-q"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        time.sleep(0.3)
    t0 = time.time_ns()
    proc = subprocess.run(strace_cmd, timeout=timeout, env=env)
    if tcpdump is not None:
        time.sleep(0.2)
        tcpdump.terminate()
        tcpdump.wait(timeout=5)
    result = CollectResult(exit_code=proc.returncode, trace_path=trace_path, events_path=events_path, pcap_path=pcap_path)
    if events_path.exists():
        for line in events_path.read_text().splitlines():
            if line.strip():
                try:
                    result.launcher_events.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    if trace_path.exists():
        result.strace_events = parse_strace(trace_path.read_text(errors="replace"), t0, outdir)
    if pcap_path is not None and pcap_path.exists():
        result.pcap_flows = _read_pcap(pcap_path)
    return result
