# Concepts

Second-brain semantic layer: nouns map atomically to file sets (EXTRACTED); verbs aggregate structural edges (INFERRED).

| Concept | Files | Mentions | Top Files |
|---------|-------|----------|-----------|
| `run` | 15 | 27 | `core/ww_launch.c`, `core/ww_pipeline.c`, `deploy.sh`, `rules/volatility/ww_cvm_scan.py`, `tests/bdd.py` |
| `load` | 14 | 23 | `core/ww_beacon.c`, `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_host.c`, `core/ww_launch.c` |
| `source` | 12 | 14 | `core/ww_beacon.c`, `core/ww_crypto.c`, `core/ww_host.c`, `core/ww_http.c`, `core/ww_io.c` |
| `key` | 11 | 22 | `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_launch.c`, `tests/test_lazyc2_link.py`, `tests/test_native_beacon.py` |
| `pack` | 10 | 17 | `core/ww_tasking.c`, `core/ww_tasking.h`, `tests/bdd.py`, `tests/test_manifest.py`, `tests/test_rules.py` |
| `gnu` | 10 | 10 | `core/ww_beacon.c`, `core/ww_crypto.c`, `core/ww_host.c`, `core/ww_http.c`, `core/ww_io.c` |
| `report` | 9 | 16 | `core/ww_beacon.c`, `scenarios/S09_frosty_bridge/component.py`, `tests/t_ww.py`, `tests/test_lazyc2_link.py`, `tests/test_report.py` |
| `payload` | 8 | 15 | `scenarios/S01_compile_on_victim/payload.c`, `scenarios/S02_encrypted_tasking/payload.c`, `scenarios/S09_frosty_bridge/component.py`, `scenarios/_template/payload.c`, `tests/bdd.py` |
| `all` | 8 | 12 | `core/ww_io.c`, `core/ww_io.h`, `core/ww_launch.c`, `core/ww_loader.c`, `core/ww_slot.c` |
| `read` | 8 | 12 | `core/ww_http.c`, `core/ww_io.c`, `core/ww_io.h`, `core/ww_launch.c`, `core/ww_loader.c` |
| `file` | 7 | 10 | `core/ww_io.c`, `core/ww_io.h`, `core/ww_launch.c`, `core/ww_loader.c`, `core/ww_loader.h` |
| `scenarios` | 7 | 7 | `scenarios/S01_compile_on_victim/payload.c`, `scenarios/S02_encrypted_tasking/payload.c`, `scenarios/S09_frosty_bridge/component.py`, `scenarios/S09_frosty_bridge/driver.py`, `scenarios/S10_benign_jit/driver.py` |
| `canary` | 6 | 22 | `core/ww_launch.c`, `oracle/canary.py`, `tests/bdd.py`, `tests/t_ww.py`, `tests/test_canary.py` |
| `tasking` | 6 | 20 | `core/ww_tasking.c`, `core/ww_tasking.h`, `scenarios/S02_encrypted_tasking/payload.c`, `tests/test_tasking.py`, `ww/runner.py` |
| `compile` | 6 | 10 | `core/ww_beacon.c`, `core/ww_pipeline.c`, `core/ww_pipeline.h`, `scenarios/S01_compile_on_victim/payload.c`, `tests/test_host.py` |
| `profile` | 6 | 9 | `core/ww_launch.c`, `oracle/canary.py`, `scenarios/S10_benign_jit/driver.py`, `tests/test_manifest.py`, `tests/test_validate.py` |
| `decode` | 6 | 8 | `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_host.c`, `core/ww_lzss.c`, `core/ww_lzss.h` |
| `one` | 6 | 7 | `deploy.sh`, `oracle/canary.py`, `scenarios/S09_frosty_bridge/component.py`, `tests/mutation.py`, `ww/hostctl.py` |
| `when` | 6 | 7 | `tests/test_manifest.py`, `tests/test_tasking.py`, `tests/test_validate.py`, `ww/lazyc2_link.py`, `ww/manifest.py` |
| `write` | 6 | 7 | `core/ww_http.c`, `core/ww_io.c`, `core/ww_io.h`, `core/ww_launch.c`, `tests/t_ww.py` |
| `validate` | 5 | 17 | `oracle/canary.py`, `tests/test_validate.py`, `ww/cli.py`, `ww/manifest.py`, `ww/validate.py` |
| `bof` | 5 | 15 | `core/ww_beacon.c`, `core/ww_launch.c`, `core/ww_loader.c`, `core/ww_loader.h`, `tests/t_ww.py` |
| `check` | 5 | 8 | `oracle/canary.py`, `tests/spec_check.py`, `tests/t_ww.py`, `tests/test_validate.py`, `ww/validate.py` |
| `contract` | 5 | 8 | `core/ww_launch.c`, `oracle/canary.py`, `tests/t_ww.py`, `tests/test_canary.py`, `ww/validate.py` |
| `build` | 5 | 7 | `oracle/canary.py`, `tests/t_ww.py`, `ww/cli.py`, `ww/hostctl.py`, `ww/manifest.py` |
| `hex` | 5 | 7 | `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_host.c`, `oracle/canary.py`, `ww/manifest.py` |
| `json` | 5 | 7 | `core/ww_crypto.c`, `core/ww_crypto.h`, `tests/t_ww.py`, `tests/test_rules.py`, `ww/lazyc2_link.py` |
| `magic` | 5 | 6 | `core/ww_launch.c`, `core/ww_tasking.h`, `rules/volatility/ww_cvm_scan.py`, `tests/test_rules.py`, `tests/test_tasking.py` |
| `unpack` | 5 | 6 | `core/ww_tasking.c`, `core/ww_tasking.h`, `tests/bdd.py`, `tests/test_tasking.py`, `ww/tasking.py` |
| `encode` | 5 | 5 | `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_lzss.c`, `core/ww_lzss.h`, `ww/tasking.py` |
| `memfd` | 5 | 5 | `core/ww_io.c`, `core/ww_io.h`, `core/ww_launch.c`, `tests/test_native_beacon.py`, `ww/hostctl.py` |
| `request` | 5 | 5 | `core/ww_http.c`, `core/ww_http.h`, `tools/ww_mock_c2.c`, `ww/hostctl.py`, `ww/lazyc2_link.py` |
| `set` | 5 | 5 | `core/ww_beacon.c`, `core/ww_loader.c`, `tests/test_c_beacon.py`, `tests/test_native_beacon.py`, `ww/lazyc2_link.py` |
| `lzss` | 4 | 15 | `core/ww_lzss.c`, `core/ww_lzss.h`, `tests/test_tasking.py`, `ww/tasking.py` |
| `lazyc2` | 4 | 12 | `tests/test_lazyc2_link.py`, `tests/test_native_beacon.py`, `ww/cli.py`, `ww/lazyc2_link.py` |
| `manifest` | 4 | 11 | `tests/test_manifest.py`, `ww/lazyc2_link.py`, `ww/manifest.py`, `ww/runner.py` |
| `beacon` | 4 | 10 | `core/ww_beacon.c`, `tests/test_c_beacon.py`, `tests/test_native_beacon.py`, `ww/lazyc2_link.py` |
| `host` | 4 | 10 | `core/ww_host.c`, `tests/test_host.py`, `ww/hostctl.py`, `ww/runner.py` |
| `rat` | 4 | 10 | `core/ww_crypto.c`, `core/ww_crypto.h`, `tests/test_native_beacon.py`, `ww/lazyc2_link.py` |
| `elf` | 4 | 9 | `core/ww_beacon.c`, `core/ww_jump.S`, `core/ww_loader.c`, `core/ww_loader.h` |
| `max` | 4 | 8 | `core/ww_beacon.c`, `core/ww_launch.c`, `core/ww_slot.h`, `tools/ww_mock_c2.c` |
| `yaml` | 4 | 8 | `tests/test_rules.py`, `tests/test_runner.py`, `tests/test_validate.py`, `ww/runner.py` |
| `aes` | 4 | 7 | `core/ww_crypto.c`, `tests/test_tasking.py`, `ww/lazyc2_link.py`, `ww/tasking.py` |
| `envelope` | 4 | 7 | `core/ww_crypto.c`, `core/ww_crypto.h`, `tests/test_lazyc2_link.py`, `ww/lazyc2_link.py` |
| `loader` | 4 | 7 | `core/ww_loader.c`, `core/ww_loader.h`, `tests/test_runner.py`, `ww/runner.py` |
| `release` | 4 | 7 | `core/ww_loader.c`, `core/ww_loader.h`, `deploy.sh`, `scripts/release.sh` |
| `decrypt` | 4 | 6 | `core/ww_crypto.c`, `core/ww_crypto.h`, `ww/lazyc2_link.py`, `ww/tasking.py` |
| `resolve` | 4 | 6 | `core/ww_crypto.c`, `core/ww_crypto.h`, `core/ww_slot.c`, `ww/lazyc2_link.py` |
| `call` | 4 | 5 | `core/ww_host.c`, `core/ww_slot.c`, `core/ww_slot.h`, `ww/hostctl.py` |
| `find` | 4 | 5 | `core/ww_launch.c`, `core/ww_slot.c`, `core/ww_slot.h`, `tests/bdd.py` |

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
| `elf` | `depends_on` | `load` | 0.40 |
| `gnu` | `depends_on` | `decrypt` | 0.40 |
| `gnu` | `depends_on` | `envelope` | 0.40 |
| `gnu` | `depends_on` | `hex` | 0.40 |
| `gnu` | `depends_on` | `json` | 0.40 |
| `gnu` | `depends_on` | `key` | 0.40 |
| `gnu` | `depends_on` | `memfd` | 0.40 |
| `gnu` | `depends_on` | `rat` | 0.40 |
| `gnu` | `depends_on` | `read` | 0.40 |
| `gnu` | `depends_on` | `resolve` | 0.40 |
| `gnu` | `depends_on` | `write` | 0.40 |
| `key` | `depends_on` | `decrypt` | 0.40 |
| `key` | `depends_on` | `envelope` | 0.40 |
| `key` | `depends_on` | `json` | 0.40 |
| `key` | `depends_on` | `rat` | 0.40 |
| `key` | `depends_on` | `resolve` | 0.40 |
| `read` | `depends_on` | `load` | 0.40 |
| `report` | `depends_on` | `load` | 0.40 |
| `set` | `depends_on` | `load` | 0.40 |
| `source` | `depends_on` | `decrypt` | 0.40 |
| `source` | `depends_on` | `envelope` | 0.40 |
| `source` | `depends_on` | `hex` | 0.40 |
| `source` | `depends_on` | `json` | 0.40 |
| `source` | `depends_on` | `key` | 0.40 |
| `source` | `depends_on` | `memfd` | 0.40 |
| `source` | `depends_on` | `rat` | 0.40 |
| `source` | `depends_on` | `read` | 0.40 |
| `source` | `depends_on` | `resolve` | 0.40 |
| `source` | `depends_on` | `write` | 0.40 |
| `all` | `depends_on` | `file` | 0.30 |
| `all` | `depends_on` | `load` | 0.30 |
| `beacon` | `depends_on` | `load` | 0.30 |
| `bof` | `depends_on` | `elf` | 0.30 |

## Dialectic Prompts

- Thesis: `aes` centralizes 4 files; Antithesis: `decrypt` pulls 4 files with 3 shared (Jaccard 0.60); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `envelope` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `lzss` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `rat` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `resolve` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `all` centralizes 8 files; Antithesis: `file` pulls 7 files with 4 shared (Jaccard 0.36); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?
- Thesis: `all` centralizes 8 files; Antithesis: `find` pulls 4 files with 3 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `all` centralizes 8 files; Antithesis: `memfd` pulls 5 files with 3 shared (Jaccard 0.30); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `all` centralizes 8 files; Antithesis: `read` pulls 8 files with 4 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `beacon` centralizes 4 files; Antithesis: `lazyc2` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
