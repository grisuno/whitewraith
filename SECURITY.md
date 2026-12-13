# Security policy

## What WhiteWraith is

A defensive research harness: it reproduces a known offensive pattern in a
lab, records ground truth, and validates detections. It is not a weaponized
implant and does not ship a delivery mechanism.

## Hard non-goals

- No persistence, no lateral movement, no credential access, no exfiltration.
- No AV/EDR bypass development. Windows telemetry (Sysmon/ETW/AMSI) is
  **observed**, never evaded.
- No real C2 infrastructure is required or bundled. LazyOwn/lazyc2 integration
  is a lab channel for shipping oracle manifests.
- The reflective loader and memfd exec profiles exist only to produce
  telemetry; treat binaries produced here as malware-adjacent test artifacts.

## Running safely

- Use the `lab/` container or a disposable VM for artifact packs.
- `host + netns` is for development only; official packs are generated in a VM.
- Never run scenarios on a machine you do not own.
- Artifacts contain executable memory dumps: handle as untrusted input.

## Reporting

Open an issue at https://github.com/grisuno/whitewraith/issues for
vulnerabilities in the harness itself (parsers, collectors, rule engine).

## Supported versions

| Version | Supported |
|---|---|
| 0.x (pre-release) | best effort |
