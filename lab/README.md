# Lab

Isolation policy:

- **Development:** host + `netns` (fast). `bin/ww run ... --capture` captures on
  `lo` only.
- **Official artifact packs:** disposable VM / container. The harness is
  lab-only (see `SECURITY.md`).

## Docker victim

`docker-compose.yml` builds a privileged victim container so `strace`,
`/proc/<pid>/mem` sampling and `tcpdump` work. Mount the sibling toolchain
sources (`miniGCC`, `ld`, `cvm`) at `/tools`:

```sh
WW_TOOLS=$HOME/src_note/c/boot/repo docker compose -f lab/docker-compose.yml run --rm victim
```

## Optional profiles

- `--profile c2`: runs a LazyOwn `lazyc2.py` from `${LAZYOWN_DIR}`.
- `--profile ids`: replays a captured pcap through Suricata/Zeek images with
  the shipped rules.

Windows telemetry is collected on a real Windows VM with Sysmon installed
(operator prerequisite), using `collector/windows/ww_collect_win.ps1`.
