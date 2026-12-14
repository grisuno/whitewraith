# whitewraith API Reference

> Generated offline by readmenator: 44 modules, 343 documented entities, documentation coverage 14.1% (37/263 public items). Deterministic, zero tokens: signatures from source, docs parsed from Google, NumPy, reST, Javadoc/JSDoc/Doxygen, C# XML, and Rustdoc comments.

Navigate: [Interactive architecture and flows](flows.html) | [Architecture and flows (Mermaid)](architecture.md) | [Class hierarchy](classes.md) | [General index](genindex.md) | [Coverage and warnings](COVERAGE.md) | [`api/index.json`](api/index.json) | [HTML browser](index.html)

Languages: S (1), c (16), h (8), py (16), sh (3)

## Modules

### `.`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`app`](modules/app.py.md) | app.py | 0 | 0 | 100.0% |
| [`deploy.sh`](modules/deploy.sh.md) | deploy.sh -- one-liner deploy via deploynator (generic per-repo script). | 0 | 1 | 100.0% |
| [`install.sh`](modules/install.sh.md) |  | 0 | 0 | 0.0% |

### `core`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`core/ww_beacon.c`](modules/core.ww_beacon.c.md) |  | 3 | 5 | 0.0% |
| [`core/ww_crypto.c`](modules/core.ww_crypto.c.md) |  | 0 | 11 | 0.0% |
| [`core/ww_crypto.h`](modules/core.ww_crypto.h.md) |  | 0 | 10 | 0.0% |
| [`core/ww_host.c`](modules/core.ww_host.c.md) |  | 0 | 2 | 0.0% |
| [`core/ww_http.c`](modules/core.ww_http.c.md) |  | 1 | 2 | 0.0% |
| [`core/ww_http.h`](modules/core.ww_http.h.md) |  | 1 | 1 | 0.0% |
| [`core/ww_io.c`](modules/core.ww_io.c.md) |  | 0 | 5 | 0.0% |
| [`core/ww_io.h`](modules/core.ww_io.h.md) |  | 0 | 4 | 0.0% |
| [`core/ww_jump.S`](modules/core.ww_jump.S.md) |  | 0 | 1 | 0.0% |
| [`core/ww_launch.c`](modules/core.ww_launch.c.md) |  | 2 | 13 | 0.0% |
| [`core/ww_loader.c`](modules/core.ww_loader.c.md) |  | 1 | 8 | 0.0% |
| [`core/ww_loader.h`](modules/core.ww_loader.h.md) |  | 1 | 7 | 0.0% |
| [`core/ww_lzss.c`](modules/core.ww_lzss.c.md) |  | 2 | 8 | 0.0% |
| [`core/ww_lzss.h`](modules/core.ww_lzss.h.md) |  | 0 | 3 | 0.0% |
| [`core/ww_pipeline.c`](modules/core.ww_pipeline.c.md) |  | 0 | 3 | 0.0% |
| [`core/ww_pipeline.h`](modules/core.ww_pipeline.h.md) |  | 1 | 2 | 0.0% |
| [`core/ww_slot.c`](modules/core.ww_slot.c.md) |  | 0 | 7 | 0.0% |
| [`core/ww_slot.h`](modules/core.ww_slot.h.md) |  | 1 | 7 | 0.0% |
| [`core/ww_tasking.c`](modules/core.ww_tasking.c.md) |  | 0 | 2 | 0.0% |
| [`core/ww_tasking.h`](modules/core.ww_tasking.h.md) |  | 0 | 5 | 0.0% |

### `oracle`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`oracle.canary`](modules/oracle.canary.py.md) | Canary contract helpers. | 0 | 3 | 100.0% |

### `rules/volatility`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`rules.volatility.ww_cvm_scan`](modules/rules.volatility.ww_cvm_scan.py.md) | Volatility 3 plugin: scan process memory for CVM v2 modules (magic CVM\x04). | 1 | 2 | 50.0% |

### `scenarios/S01_compile_on_victim`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`scenarios/S01_compile_on_victim/payload.c`](modules/scenarios.S01_compile_on_victim.payload.c.md) |  | 0 | 1 | 0.0% |

### `scenarios/S02_encrypted_tasking`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`scenarios/S02_encrypted_tasking/payload.c`](modules/scenarios.S02_encrypted_tasking.payload.c.md) |  | 0 | 1 | 0.0% |

### `scenarios/S09_frosty_bridge`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`scenarios.S09_frosty_bridge.component`](modules/scenarios.S09_frosty_bridge.component.py.md) | One FrostyStash-style component: net, bridge or system. | 0 | 3 | 25.0% |
| [`scenarios.S09_frosty_bridge.driver`](modules/scenarios.S09_frosty_bridge.driver.py.md) | FrostyStash-style decomposition driver: net + bridge + system over SQLite. | 0 | 0 | 100.0% |

### `scenarios/S10_benign_jit`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`scenarios.S10_benign_jit.driver`](modules/scenarios.S10_benign_jit.driver.py.md) | Benign JIT-like workload for the negative corpus (profile N). | 0 | 0 | 100.0% |

### `scenarios/_template`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`scenarios/_template/payload.c`](modules/scenarios._template.payload.c.md) |  | 0 | 1 | 0.0% |

### `scripts`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`scripts/release.sh`](modules/scripts.release.sh.md) |  | 0 | 0 | 0.0% |

### `tools`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`tools/ww_mock_c2.c`](modules/tools.ww_mock_c2.c.md) |  | 0 | 3 | 0.0% |
| [`tools/ww_morph.c`](modules/tools.ww_morph.c.md) |  | 0 | 1 | 0.0% |

### `ww`

| Module | Summary | Types | Callables | Coverage |
|---|---|---|---|---|
| [`ww`](modules/ww.__init__.py.md) | WhiteWraith: differential-detection research harness. | 0 | 0 | 100.0% |
| [`ww.cli`](modules/ww.cli.py.md) | ww CLI: build, pack, run, validate, report, keygen, verify. | 0 | 13 | 7.1% |
| [`ww.collector`](modules/ww.collector.py.md) | Ground-truth collector: strace syscall trace + launcher memory events (+ optional pcap). | 1 | 3 | 40.0% |
| [`ww.hostctl`](modules/ww.hostctl.py.md) | Resident CVM host client. | 2 | 10 | 23.1% |
| [`ww.lazyc2_link`](modules/ww.lazyc2_link.py.md) | lazyc2 protocol client: AES-256-CFB envelope, /command/{id} GET poll and POST report. | 1 | 8 | 40.0% |
| [`ww.manifest`](modules/ww.manifest.py.md) | Oracle manifest: build, validate, sign and verify with ssh-keygen (ed25519). | 0 | 12 | 61.5% |
| [`ww.report`](modules/ww.report.py.md) | Differential coverage matrix across the three execution profiles. | 0 | 3 | 25.0% |
| [`ww.runner`](modules/ww.runner.py.md) | Scenario runner: tasking -> launcher -> collector -> signed oracle manifest. | 1 | 9 | 18.2% |
| [`ww.tasking`](modules/ww.tasking.py.md) | WWT1 tasking frame: LZSS (Okumura EI=11/EJ=4), AES-256-CFB, or both. | 0 | 4 | 20.0% |
| [`ww.validate`](modules/ww.validate.py.md) | Rule pack validation: YARA, Sigma (subset), Suricata content, plus engine skips. | 2 | 14 | 11.8% |
