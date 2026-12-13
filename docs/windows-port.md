# Windows port (P2)

Status: scaffolded. The Linux matrix is the reference; Windows numbers must be
produced on a Windows lab VM before they are claimed anywhere.

## Substrate

- Beacon core: [grisuno/blacksandbeacon](https://github.com/grisuno/blacksandbeacon)
  (`include/beacon_common.c`, ELF BOF loader today; Windows COFF BOF support is
  tracked upstream, do not fork it here).
- Reference implant: [grisuno/beacon](https://github.com/grisuno/beacon).
- C2: LazyOwn `lazyc2.py` (`/command/<id>` poll, `/report/` envelope).

Clone the Windows-side repos into `$TOOLS` (or a temp dir) when executing P2;
nothing in this repo vendors them.

## Profiles on Windows

| Profile | Mechanism | Telemetry |
|---|---|---|
| A | CVM interpreter (cvm2, Windows build) | no executable mapping, CVM magic in private memory |
| B | CVM JIT | RWX anon region (VirtualAlloc/VirtualProtect) |
| C | native PE/COFF via blacksandbeacon loader | thread start outside image, private exec memory |

## Telemetry (observe only)

Collectors are observers. No AMSI/ETW patch, no hook removal, no bypass.

- Sysmon: EID 1 (process create), 7 (image load), 8 (CreateRemoteThread),
  10 (process access), 11 (file create), 22 (DNS), 23/26 (delete).
- ETW: Microsoft-Windows-Kernel-Process, DotNET/CLR provider for AMSI events.
- AMSI: record scan buffer events from the provider; never disable it.
- Defender: `Get-MpThreatDetection` after the run (read-only).

`collector/windows/ww_collect_win.ps1` exports the relevant Sysmon/Defender
state to JSON next to the oracle manifest. It performs no configuration
changes: Sysmon config is an operator prerequisite.

## Rules

- `rules/sigma/win/ww_sysmon_clr_amsi.yml`: managed runtime/AMSI image loads in
  a non-.NET process.
- Extend `rules/yara/` unchanged: memory rules are OS-agnostic.
- Volatility: `rules/volatility/ww_cvm_scan.py` is Windows-shaped already.

## Gate

Same tasking, three profiles, and a documented telemetry delta vs Linux. Any
rule whose verdict changes must be listed in `docs/differential-matrix.md`
with its Windows column.
