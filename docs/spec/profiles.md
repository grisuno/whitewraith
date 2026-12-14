# Execution profiles

One scenario, four observable surfaces. Same payload source, same toolchain
(`miniGCC -> ld`), different execution substrate.

## A - `cvm-interp`

`cvm <module.cvm>` (cvm2 interpreter, `cvm2/cvm.c`).

- Module magic `CVM\x04` v2 is decompressed from the RLE data section into
  the heap; the canary lives in that data region.
- **No executable mapping is ever created.** No RWX, no W->X.
- Detection surface: CVM magic in private memory, compiler/linker process
  chain, fileless toolchain arguments.

## B - `cvm-jit`

`cvm <module.cvm> --jit` (baseline JIT, `cvm2/cvm_jit*.c`).

- The JIT buffer is `mmap(PROT_READ|PROT_WRITE|PROT_EXEC, MAP_ANONYMOUS)`
  (`cvm_jit_x86.c:29-30`), grown by remap. **There is no W^X**: the region is
  RWX for its lifetime.
- Detection surface: anonymous RWX region - the strongest memory signal in
  the matrix - plus everything from A.

## C - `elf-exec`

`ld -f elf` output executed directly from a memfd: `execveat(fd, "",
argv, NULL, AT_EMPTY_PATH)`.

- Kernel maps the ELF from `/memfd:ww-elf (deleted)`; `proc.exec` shows the
  memfd path; the canary is in the RX file-backed segment.
- Detection surface: memfd exec (Sigma/Falco/auditd), `/memfd:` process image.

## C - `elf-reflect`

The same ELF is loaded by `ww_launch`'s reflective loader: `PT_LOAD` segments
are mapped anonymously, written, then `mprotect`ed to their final protection
(R / RW / RX), and entry is jumped to with a hand-built stack.

- No `execve`, no memfd image: `anon` RX region with ELF magic and canary,
  one W->X `mprotect`.
- Caveat: W->X is only observable through syscall tracing (strace, eBPF,
  auditd). The region sampler runs every 5 ms and sees the final RX state, so a
  fast RW -> RX transition can be missed in `mem.region` events; the
  `mem.mprotect` event in `strace.log` is the authoritative signal.
- Detection surface: anonymous executable ELF + mprotect W->X, YARA memory,
  Volatility anon-exec scan.

## Why it matters

The matrix in `docs/differential-matrix.md` shows which rule families are
substrate-specific. Interpreter execution kills every anon-RX/exec rule;
JIT execution kills W^X-based rules; memfd-exec kills nothing memory-side but
lights up process-image rules; reflective loading is invisible to exec-based
telemetry but loud to memory scanners.

## Gate contract (payload ABI)

Payloads **must** block on `read(0, buf, 1)` before doing observable work:

- The launcher keeps stdin connected to a pipe and samples `/proc/<pid>` for a
  fixed window while the payload is blocked, then writes one byte and closes.
- `cvm`'s `OP_SYSCALL` read blocks exactly like Linux `read`, so the contract
  holds on A and B; C-exec inherits the pipe; C-reflect has an extra loader
  gate: the loader consumes one byte before jumping, the payload consumes the
  second, then sees EOF.
- A payload that never reads stdin still runs, but its sampling window races
  the process lifetime and the manifest may miss regions (`tests/t_ww.py` T1
  pins the short-lived behavior).
- `cvm` blocks inside `OP_SYSCALL` read after loading the module and before
  running the payload body, so profiles A/B honor the contract natively.
- Reflect entry sets `rsp % 16 == 8`, the SysV function-entry convention;
  minimal payloads work with either convention, and both the gcc fixture
  (T4) and the miniGCC `_start` (S01) are validated with it.
- BOF mode (`ww_launch --bof`) loads, relocates and `mprotect`s the ELF
  relocatable *before* reading the gate, so the sampling window sees the
  mapped BOF.
