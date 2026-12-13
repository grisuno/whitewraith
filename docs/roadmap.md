# Roadmap

| Phase | Content | Gate | Status |
|---|---|---|---|
| P0 | repo skeleton, threat model, schema v1, canary contract, ATT&CK layer | contract + schema frozen after S01 PoC | done |
| P1 | Linux core: memfd pipeline, oracle v1, S01, artifact packs, 3 profiles | manifest reproduces every expected event in the 3 profiles | done |
| P2 | Windows port via blackbasaltbeacon; Sysmon/ETW/AMSI collectors (observe only); differential matrix | same tasking, three profiles, documented telemetry delta | scaffolded (`docs/windows-port.md`, `collector/windows/`, `rules/sigma/win/`) |
| P3 | rule-lab + starter packs (YARA/Sigma/Suricata/Falco/Zeek/CAPA/Volatility) + CI harness | >=1 validated rule per capability, FP=0 on the benign corpus (documented exceptions) | done for S01; engines missing locally report SKIP |
| P4 | scenario/rule marketplace, Atomic/Caldera exports, docs + ReadMenator KB | community can add a scenario without touching core | exports + template done |
| P5 | maintenance: schema versioning, per-release regression, detection advisories | - | versioning policy + advisories template + release script |

## Validation gates as implemented

- `bin/ww validate` exits non-zero on any `FAIL`, prints per-rule TP/FP/FN and
  precision/recall.
- Engines that are not installed (Suricata, Zeek, Falco, CAPA, Volatility)
  degrade to `SKIP` with the shipped rule untouched.
- Known documented exceptions: `WW_InMemory_ELF` matches `[vdso]` in every
  process (precision 0.5). `WW_InMemory_ELF_WW` is the payload-only refinement
  (precision 1.0).

## Scenarios

- S01: compile-on-victim through the three profiles (done).
- S02: AES-encrypted tasking (mode 1/2) - detection of encrypted C2 bodies (done, profile A).
- S09: frosty-bridge host decomposition - three processes, SQLite bus, unix
  socket IPC, GUID-keyed morph strings, companion C deobfuscator (done).
- S03: resident module re-invocation as a scenario (the primitive is done:
  `ww_host` + `bin/ww beacon` module commands).
- S04: self-delete of the staged copy (T1070.004).
- S05: beaconing + jitter against lazyc2 with pcap capture (JA4 once a TLS
  parser lands). The beacon loop itself is implemented (`bin/ww beacon`).
