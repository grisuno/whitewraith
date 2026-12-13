"""Resident CVM host client.

`build/bin/ww_host` keeps compiled CVM modules in memory; this wrapper drives
it over a line protocol and compiles C sources to CVM without touching disk
(WW deframes source -> memfd -> miniGCC -> ld -> CVM bytes).
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

from . import tasking

ROOT = Path(__file__).resolve().parent.parent
BIN = ROOT / "build" / "bin"
HOST_BIN = BIN / "ww_host"
LAUNCHER = BIN / "ww_launch"


class CvmHostError(RuntimeError):
    pass


class CvmHost:
    """One long-lived ww_host process; module state survives between calls."""

    def __init__(self, binary: Path = HOST_BIN) -> None:
        self.binary = Path(binary)
        self.proc: subprocess.Popen | None = None

    def start(self) -> "CvmHost":
        if not self.binary.exists():
            raise CvmHostError(f"{self.binary} not built (run: make tools)")
        self.proc = subprocess.Popen(
            [str(self.binary)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
        )
        self._read()
        return self

    def _read(self) -> str:
        assert self.proc and self.proc.stdout
        line = self.proc.stdout.readline()
        if not line:
            raise CvmHostError("ww_host exited unexpectedly")
        return line.rstrip("\n")

    def request(self, line: str) -> str:
        if not self.proc or self.proc.poll() is not None:
            self.start()
        assert self.proc and self.proc.stdin
        self.proc.stdin.write(line + "\n")
        self.proc.stdin.flush()
        return self._read()

    def load(self, slot: str, data: bytes) -> str:
        return self.request(f"load {slot} {data.hex()}")

    def call(self, slot: str, func: str, args: tuple[int, ...] = ()) -> str:
        parts = ["call", slot, func] + [str(a) for a in args]
        return self.request(" ".join(parts))

    def drop(self, slot: str) -> str:
        return self.request(f"drop {slot}")

    def jit(self, slot: str, enabled: bool) -> str:
        return self.request(f"jit {slot} {'on' if enabled else 'off'}")

    def list(self) -> str:
        if not self.proc or self.proc.poll() is not None:
            self.start()
        assert self.proc and self.proc.stdin
        self.proc.stdin.write("list\n")
        self.proc.stdin.flush()
        lines = []
        while True:
            line = self._read()
            lines.append(line)
            if line.startswith("ok list") or line.startswith("err"):
                break
        return "\n".join(lines)

    def stop(self) -> None:
        if self.proc:
            if self.proc.poll() is None:
                try:
                    self.request("exit")
                except CvmHostError:
                    pass
            for pipe in (self.proc.stdin, self.proc.stdout, self.proc.stderr):
                if pipe:
                    pipe.close()
            self.proc.wait(timeout=5)
        self.proc = None


def compile_cvm(source: bytes, pack: bool = True, emit: str = "cvm") -> bytes:
    """Compile C source to CVM in memory; returns the module bytes."""
    if not LAUNCHER.exists():
        raise CvmHostError(f"{LAUNCHER} not built (run: make)")
    for tool in ("minigcc", "ld"):
        if not (BIN / tool).exists():
            raise CvmHostError(f"{BIN / tool} not built (run: make tools)")
    fd = os.memfd_create("ww-module")
    try:
        payload = tasking.pack(source) if pack else source
        os.write(fd, payload)
        os.lseek(fd, 0, os.SEEK_SET)
        path = f"/proc/self/fd/{fd}"
        cmd = [str(LAUNCHER)]
        cmd += ["--tasking", path] if pack else ["--source", path]
        cmd += [
            "--minigcc", str(BIN / "minigcc"),
            "--ld", str(BIN / "ld"),
            "--compile-only", "--emit", emit,
        ]
        proc = subprocess.run(cmd, pass_fds=(fd,), capture_output=True)
        if proc.returncode != 0:
            raise CvmHostError(proc.stderr.decode(errors="replace"))
        return proc.stdout
    finally:
        os.close(fd)
