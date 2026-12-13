# Oracle manifest v1

Schema: `oracle/schema/v1.json`. One manifest per run (scenario x profile x
c-mode). The manifest is **raw ground truth**: rule verdicts never go in it.

## Fields

| field | meaning |
|---|---|
| `schema` | `whitewraith.oracle/v1` |
| `run_id` | `<Sxx>-<PROFILE>-<UTC stamp>-<rand>` |
| `scenario`, `profile`, `profile_kind` | identity of the run |
| `tasking` | `frame: WWT1`, `mode`, sha256 of the frame |
| `artifacts` | sha256 of `payload.c/.s/.cvm/.elf` |
| `events` | ordered event list (below) |
| `canaries` | token + every memory hit |
| `expected_detections` | what the scenario declares should fire |

## Event sources

| type | source | notes |
|---|---|---|
| `proc.exec`, `proc.clone`, `mem.mmap`, `mem.mprotect`, `memfd.create`, `file.unlink` | strace (`-f -y -ttt`) | `t_mono_ns` is a wall-clock delta from run start |
| `mem.region`, `mem.magic`, `canary.hit`, `profile`, `profile.exit`, `stage`, `artifact`, `tasking`, `canary` | `ww_launch` | `t_mono_ns` is CLOCK_MONOTONIC |
| `net.flow` | tcpdump pcap (`--capture`) | 5-tuple and byte counts; `ja4` is null until a TLS parser lands |

Both clocks are monotonic in practice; the mixed origin is a documented
limitation, not a security property. Order events by `t_mono_ns` only within
one source family.

## Memory region semantics

`ww_launch` samples `/proc/<pid>/maps` + `/proc/<pid>/mem` every 5 ms while the
profile process is gated on a blocking `read(0)` (see the gate contract in
`profiles.md`). Regions are emitted on every `addr+perms+backed` state change,
so RW->RX transitions show up as two events.

- `mem.region`: executable regions only (`backed`: `anon`/`memfd`/`file`, `path`).
- `mem.magic`: ELF magic at region base, CVM v2 magic anywhere in an anon region.
- `canary.hit`: contract token found in a readable region.
- `dump/mem_*.bin`: max 64 KiB around the hit. Complete payloads live in
  `dump/payload.*`.
- Sampling is probabilistic by design: 1 MiB windows with stride, at most 6
  scans per region, 24 MiB per sample. A canary deep inside a huge region can
  be missed; the manifest is a lower bound on what was resident.
- `canary.rejected` lists prefix-matching candidates that failed the frozen
  contract; `reflect.error` records a reflective-load failure reason;
  `sample.degraded` means `/proc/pid/mem` was unreadable (permission), so
  memory rules cannot be validated for that run.

`[vdso]` is an anonymous executable ELF64 ET_DYN region. It is recorded with
`path: "[vdso]"` and must be excluded by any ELF-in-memory rule or its consumer.
This is the documented false positive of `WW_InMemory_ELF`.

## Signing

```sh
ssh-keygen -Y sign -f artifacts/keys/ww_ed25519 -n whitewraith-manifest manifest.json
ssh-keygen -Y verify -f artifacts/keys/allowed_signers -I ww@lab \
  -n whitewraith-manifest -s manifest.json.sig < manifest.json
```
