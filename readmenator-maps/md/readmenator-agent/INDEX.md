# Index

| File | Purpose | Subsystem | Symbols | Used by |
|------|---------|-----------|---------|---------|
| `app.py` | Autor: Gris Iscomeback Correo electrónico: grisiscomeback[at]gmail[dot]com Fecha de creación... | root | 0 | 0 |
| `core/ww_beacon.c` | - | core | 27 | 0 |
| `core/ww_crypto.c` | - | core | 14 | 0 |
| `core/ww_crypto.h` | - | core | 11 | 4 |
| `core/ww_host.c` | - | core | 7 | 0 |
| `core/ww_http.c` | - | core | 7 | 0 |
| `core/ww_http.h` | - | core | 3 | 2 |
| `core/ww_io.c` | - | core | 5 | 0 |
| `core/ww_io.h` | - | core | 5 | 4 |
| `core/ww_jump.S` | - | core | 1 | 0 |
| `core/ww_launch.c` | ww_execveat: if defined(__GLIBC__) && (__GLIBC__ < 2 \|\| (__GLIBC__ == 2 && __GLIBC_MINOR__ < 34)) | core | 48 | 0 |
| `core/ww_loader.c` | - | core | 18 | 0 |
| `core/ww_loader.h` | - | core | 9 | 3 |
| `core/ww_lzss.c` | - | core | 13 | 0 |
| `core/ww_lzss.h` | - | core | 4 | 3 |
| `core/ww_pipeline.c` | - | core | 6 | 0 |
| `core/ww_pipeline.h` | - | core | 4 | 2 |
| `core/ww_slot.c` | - | core | 15 | 0 |
| `core/ww_slot.h` | - | core | 9 | 3 |
| `core/ww_tasking.c` | - | core | 4 | 0 |
| `core/ww_tasking.h` | - | core | 6 | 2 |
| `deploy.sh` | one-liner deploy via deploynator (generic per-repo script). | root | 1 | 0 |
| `install.sh` | - | root | 0 | 0 |
| `oracle/canary.py` | Canary contract helpers. | misc | 3 | 0 |
| `rules/volatility/ww_cvm_scan.py` | Volatility 3 plugin: scan process memory for CVM v2 modules (magic CVM\\x04). | misc | 5 | 0 |
| `scenarios/S01_compile_on_victim/payload.c` | - | misc | 1 | 0 |
| `scenarios/S02_encrypted_tasking/payload.c` | - | misc | 1 | 0 |
| `scenarios/S09_frosty_bridge/component.py` | One FrostyStash-style component: net, bridge or system. | S09_frosty_bridge | 5 | 0 |
| `scenarios/S09_frosty_bridge/driver.py` | FrostyStash-style decomposition driver: net + bridge + system over SQLite. | S09_frosty_bridge | 0 | 0 |
| `scenarios/S10_benign_jit/driver.py` | Benign JIT-like workload for the negative corpus (profile N). | misc | 0 | 0 |
| `scenarios/_template/payload.c` | - | misc | 1 | 0 |
| `scripts/release.sh` | - | misc | 0 | 0 |
| `tests/bdd.py` | Minimal stdlib BDD runner: Gherkin features + regex step registry. | tests | 21 | 0 |
| `tests/mutation.py` | Mutation testing: a mutant that survives means the tests are weak. | tests | 3 | 0 |
| `tests/run_all.sh` | - | tests | 0 | 0 |
| `tests/spec_check.py` | SDD checks: the specs in docs/ and the schema must match the implementation. | tests | 2 | 0 |
| `tests/t_ww.py` | T1-T6 regression harness for the oracle truth layer. | tests | 19 | 0 |
| `tests/test_c_beacon.py` | - | tests | 6 | 0 |
| `tests/test_canary.py` | - | tests | 7 | 0 |
| `tests/test_collector.py` | - | tests | 4 | 0 |
| `tests/test_host.py` | - | tests | 2 | 0 |
| `tests/test_lazyc2_link.py` | - | tests | 9 | 0 |
| `tests/test_manifest.py` | - | tests | 7 | 0 |
| `tests/test_native_beacon.py` | Native C beacon end-to-end against the C mock lazyc2 server. | tests | 10 | 0 |
| `tests/test_report.py` | - | tests | 3 | 0 |
| `tests/test_rules.py` | - | tests | 7 | 0 |
| `tests/test_runner.py` | - | tests | 4 | 0 |
| `tests/test_tasking.py` | - | tests | 10 | 0 |
| `tests/test_validate.py` | - | tests | 6 | 0 |
| `tools/ww_mock_c2.c` | - | tools | 6 | 0 |
| `tools/ww_morph.c` | - | tools | 2 | 0 |
| `ww/__init__.py` | WhiteWraith: differential-detection research harness. | ww | 0 | 9 |
| `ww/cli.py` | ww CLI: build, pack, run, validate, report, keygen, verify. | ww | 15 | 0 |
| `ww/collector.py` | Ground-truth collector: strace syscall trace + launcher memory events (+ optional pcap). | ww | 6 | 0 |
| `ww/hostctl.py` | Resident CVM host client. | ww | 13 | 1 |
| `ww/lazyc2_link.py` | lazyc2 protocol client: AES-256-CFB envelope, /command/{id} GET poll and POST report. | ww | 14 | 2 |
| `ww/manifest.py` | Oracle manifest: build, validate, sign and verify with ssh-keygen (ed25519). | ww | 12 | 0 |
| `ww/report.py` | Differential coverage matrix across the three execution profiles. | ww | 4 | 0 |
| `ww/runner.py` | Scenario runner: tasking -> launcher -> collector -> signed oracle manifest. | ww | 14 | 1 |
| `ww/tasking.py` | WWT1 tasking frame: LZSS (Okumura EI=11/EJ=4), AES-256-CFB, or both. | ww | 14 | 0 |
| `ww/validate.py` | Rule pack validation: YARA, Sigma (subset), Suricata content, plus engine skips. | ww | 21 | 0 |
