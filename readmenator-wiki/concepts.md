# Concepts

Second-brain semantic layer: nouns map atomically to file sets (EXTRACTED); verbs aggregate structural edges (INFERRED).

| Concept | Files | Mentions | Top Files |
|---------|-------|----------|-----------|
| `load` | 14 | 23 | `core/ww_beacon.c`, `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_host.c`, `core/ww_launch.c` |
| `key` | 11 | 21 | `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_launch.c`, `tests/test_lazyc2_link.py`, `tests/test_native_beacon.py` |
| `run` | 11 | 21 | `core/ww_launch.c`, `core/ww_pipeline.c`, `deploy.sh`, `rules/volatility/ww_cvm_scan.py`, `tests/run_all.sh` |
| `source` | 11 | 13 | `core/ww_beacon.c`, `core/ww_crypto.c`, `core/ww_host.c`, `core/ww_http.c`, `core/ww_io.c` |
| `gnu` | 10 | 10 | `core/ww_beacon.c`, `core/ww_crypto.c`, `core/ww_host.c`, `core/ww_http.c`, `core/ww_io.c` |
| `report` | 8 | 13 | `core/ww_beacon.c`, `scenarios/S09_frosty_bridge/component.py`, `tests/t_ww.py`, `tests/test_lazyc2_link.py`, `ww/cli.py` |
| `all` | 8 | 12 | `core/ww_io.c`, `core/ww_io.h`, `core/ww_launch.c`, `core/ww_loader.c`, `core/ww_slot.c` |
| `read` | 8 | 12 | `core/ww_http.c`, `core/ww_io.c`, `core/ww_io.h`, `core/ww_launch.c`, `core/ww_loader.c` |
| `tasking` | 6 | 20 | `core/ww_tasking.c`, `core/ww_tasking.h`, `scenarios/S02_encrypted_tasking/payload.c`, `tests/test_tasking.py`, `ww/runner.py` |
| `payload` | 6 | 13 | `scenarios/S01_compile_on_victim/payload.c`, `scenarios/S02_encrypted_tasking/payload.c`, `scenarios/S09_frosty_bridge/component.py`, `scenarios/_template/payload.c`, `tests/test_native_beacon.py` |
| `compile` | 6 | 10 | `core/ww_beacon.c`, `core/ww_pipeline.c`, `core/ww_pipeline.h`, `scenarios/S01_compile_on_victim/payload.c`, `tests/test_host.py` |
| `decode` | 6 | 8 | `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_host.c`, `core/ww_lzss.c`, `core/ww_lzss.h` |
| `file` | 6 | 8 | `core/ww_io.c`, `core/ww_io.h`, `core/ww_launch.c`, `core/ww_loader.c`, `core/ww_loader.h` |
| `pack` | 6 | 7 | `core/ww_tasking.c`, `core/ww_tasking.h`, `tests/test_rules.py`, `ww/cli.py`, `ww/tasking.py` |
| `write` | 6 | 7 | `core/ww_http.c`, `core/ww_io.c`, `core/ww_io.h`, `core/ww_launch.c`, `tests/t_ww.py` |
| `canary` | 5 | 18 | `core/ww_launch.c`, `oracle/canary.py`, `tests/t_ww.py`, `tests/test_canary.py`, `ww/validate.py` |
| `bof` | 5 | 15 | `core/ww_beacon.c`, `core/ww_launch.c`, `core/ww_loader.c`, `core/ww_loader.h`, `tests/t_ww.py` |
| `contract` | 5 | 8 | `core/ww_launch.c`, `oracle/canary.py`, `tests/t_ww.py`, `tests/test_canary.py`, `ww/validate.py` |
| `build` | 5 | 7 | `oracle/canary.py`, `tests/t_ww.py`, `ww/cli.py`, `ww/hostctl.py`, `ww/manifest.py` |
| `json` | 5 | 7 | `core/ww_crypto.c`, `core/ww_crypto.h`, `tests/t_ww.py`, `tests/test_rules.py`, `ww/lazyc2_link.py` |
| `magic` | 5 | 6 | `core/ww_launch.c`, `core/ww_tasking.h`, `rules/volatility/ww_cvm_scan.py`, `tests/test_rules.py`, `tests/test_tasking.py` |
| `one` | 5 | 6 | `deploy.sh`, `oracle/canary.py`, `scenarios/S09_frosty_bridge/component.py`, `ww/hostctl.py`, `ww/lazyc2_link.py` |
| `encode` | 5 | 5 | `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_lzss.c`, `core/ww_lzss.h`, `ww/tasking.py` |
| `memfd` | 5 | 5 | `core/ww_io.c`, `core/ww_io.h`, `core/ww_launch.c`, `tests/test_native_beacon.py`, `ww/hostctl.py` |
| `request` | 5 | 5 | `core/ww_http.c`, `core/ww_http.h`, `tools/ww_mock_c2.c`, `ww/hostctl.py`, `ww/lazyc2_link.py` |
| `scenarios` | 5 | 5 | `scenarios/S01_compile_on_victim/payload.c`, `scenarios/S02_encrypted_tasking/payload.c`, `scenarios/S09_frosty_bridge/component.py`, `scenarios/S09_frosty_bridge/driver.py`, `scenarios/_template/payload.c` |
| `set` | 5 | 5 | `core/ww_beacon.c`, `core/ww_loader.c`, `tests/test_c_beacon.py`, `tests/test_native_beacon.py`, `ww/lazyc2_link.py` |
| `lzss` | 4 | 15 | `core/ww_lzss.c`, `core/ww_lzss.h`, `tests/test_tasking.py`, `ww/tasking.py` |
| `validate` | 4 | 13 | `oracle/canary.py`, `ww/cli.py`, `ww/manifest.py`, `ww/validate.py` |
| `lazyc2` | 4 | 12 | `tests/test_lazyc2_link.py`, `tests/test_native_beacon.py`, `ww/cli.py`, `ww/lazyc2_link.py` |
| `beacon` | 4 | 10 | `core/ww_beacon.c`, `tests/test_c_beacon.py`, `tests/test_native_beacon.py`, `ww/lazyc2_link.py` |
| `host` | 4 | 10 | `core/ww_host.c`, `tests/test_host.py`, `ww/hostctl.py`, `ww/runner.py` |
| `manifest` | 4 | 10 | `tests/test_manifest.py`, `ww/lazyc2_link.py`, `ww/manifest.py`, `ww/runner.py` |
| `rat` | 4 | 9 | `core/ww_crypto.c`, `core/ww_crypto.h`, `tests/test_native_beacon.py`, `ww/lazyc2_link.py` |
| `max` | 4 | 8 | `core/ww_beacon.c`, `core/ww_launch.c`, `core/ww_slot.h`, `tools/ww_mock_c2.c` |
| `aes` | 4 | 7 | `core/ww_crypto.c`, `tests/test_tasking.py`, `ww/lazyc2_link.py`, `ww/tasking.py` |
| `envelope` | 4 | 7 | `core/ww_crypto.c`, `core/ww_crypto.h`, `tests/test_lazyc2_link.py`, `ww/lazyc2_link.py` |
| `profile` | 4 | 7 | `core/ww_launch.c`, `oracle/canary.py`, `tests/test_manifest.py`, `ww/runner.py` |
| `release` | 4 | 7 | `core/ww_loader.c`, `core/ww_loader.h`, `deploy.sh`, `scripts/release.sh` |
| `decrypt` | 4 | 6 | `core/ww_crypto.c`, `core/ww_crypto.h`, `ww/lazyc2_link.py`, `ww/tasking.py` |
| `hex` | 4 | 6 | `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_host.c`, `oracle/canary.py` |
| `resolve` | 4 | 6 | `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_slot.c`, `ww/lazyc2_link.py` |
| `call` | 4 | 5 | `core/ww_host.c`, `core/ww_slot.c`, `core/ww_slot.h`, `ww/hostctl.py` |
| `memory` | 4 | 5 | `rules/volatility/ww_cvm_scan.py`, `tests/test_c_beacon.py`, `ww/collector.py`, `ww/hostctl.py` |
| `module` | 4 | 5 | `rules/volatility/ww_cvm_scan.py`, `tests/test_c_beacon.py`, `tests/test_host.py`, `ww/hostctl.py` |
| `encrypt` | 4 | 4 | `core/ww_crypto.c`, `core/ww_crypto.h`, `ww/lazyc2_link.py`, `ww/tasking.py` |
| `free` | 4 | 4 | `core/ww_pipeline.c`, `core/ww_pipeline.h`, `core/ww_slot.c`, `tests/test_native_beacon.py` |
| `hmac` | 4 | 4 | `core/ww_crypto.c`, `core/ww_crypto.h`, `tests/test_native_beacon.py`, `ww/lazyc2_link.py` |
| `list` | 4 | 4 | `core/ww_slot.c`, `core/ww_slot.h`, `ww/hostctl.py`, `ww/manifest.py` |
| `new` | 4 | 4 | `core/ww_io.c`, `core/ww_io.h`, `core/ww_launch.c`, `oracle/canary.py` |

## Verb Edges

| Source | Verb | Target | Strength |
|--------|------|--------|----------|
| `gnu` | `depends_on` | `load` | 1.00 |
| `source` | `depends_on` | `load` | 1.00 |
| `gnu` | `depends_on` | `all` | 0.70 |
| `gnu` | `depends_on` | `file` | 0.70 |
| `source` | `depends_on` | `all` | 0.70 |
| `source` | `depends_on` | `file` | 0.70 |
| `bof` | `depends_on` | `load` | 0.50 |
| `gnu` | `depends_on` | `decode` | 0.50 |
| `gnu` | `depends_on` | `encode` | 0.50 |
| `key` | `depends_on` | `load` | 0.50 |
| `load` | `depends_on` | `all` | 0.50 |
| `load` | `depends_on` | `file` | 0.50 |
| `max` | `depends_on` | `load` | 0.50 |
| `source` | `depends_on` | `decode` | 0.50 |
| `source` | `depends_on` | `encode` | 0.50 |
| `bof` | `depends_on` | `file` | 0.40 |
| `compile` | `depends_on` | `load` | 0.40 |
| `gnu` | `depends_on` | `decrypt` | 0.40 |
| `gnu` | `depends_on` | `encrypt` | 0.40 |
| `gnu` | `depends_on` | `envelope` | 0.40 |
| `gnu` | `depends_on` | `hex` | 0.40 |
| `gnu` | `depends_on` | `hmac` | 0.40 |
| `gnu` | `depends_on` | `json` | 0.40 |
| `gnu` | `depends_on` | `key` | 0.40 |
| `gnu` | `depends_on` | `memfd` | 0.40 |
| `gnu` | `depends_on` | `new` | 0.40 |
| `gnu` | `depends_on` | `rat` | 0.40 |
| `gnu` | `depends_on` | `read` | 0.40 |
| `gnu` | `depends_on` | `resolve` | 0.40 |
| `gnu` | `depends_on` | `write` | 0.40 |
| `key` | `depends_on` | `decrypt` | 0.40 |
| `key` | `depends_on` | `encrypt` | 0.40 |
| `key` | `depends_on` | `envelope` | 0.40 |
| `key` | `depends_on` | `hmac` | 0.40 |
| `key` | `depends_on` | `json` | 0.40 |
| `key` | `depends_on` | `rat` | 0.40 |
| `key` | `depends_on` | `resolve` | 0.40 |
| `read` | `depends_on` | `load` | 0.40 |
| `report` | `depends_on` | `load` | 0.40 |
| `set` | `depends_on` | `load` | 0.40 |
| `source` | `depends_on` | `decrypt` | 0.40 |
| `source` | `depends_on` | `encrypt` | 0.40 |
| `source` | `depends_on` | `envelope` | 0.40 |
| `source` | `depends_on` | `hex` | 0.40 |
| `source` | `depends_on` | `hmac` | 0.40 |
| `source` | `depends_on` | `json` | 0.40 |
| `source` | `depends_on` | `key` | 0.40 |
| `source` | `depends_on` | `memfd` | 0.40 |
| `source` | `depends_on` | `new` | 0.40 |
| `source` | `depends_on` | `rat` | 0.40 |

## Dialectic Prompts

- Thesis: `aes` centralizes 4 files; Antithesis: `decrypt` pulls 4 files with 3 shared (Jaccard 0.60); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `encrypt` pulls 4 files with 3 shared (Jaccard 0.60); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `envelope` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `hmac` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `lzss` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `rat` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `resolve` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `all` centralizes 8 files; Antithesis: `file` pulls 6 files with 4 shared (Jaccard 0.40); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?
- Thesis: `all` centralizes 8 files; Antithesis: `memfd` pulls 5 files with 3 shared (Jaccard 0.30); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `all` centralizes 8 files; Antithesis: `new` pulls 4 files with 3 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
