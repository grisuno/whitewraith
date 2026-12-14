# orphans

*Community 6 | 26 files | cohesion 0.00*

## Definition

This community groups 26 file(s) rooted at `tests` with dominant language py (cohesion 0.00). Central symbols: `CBeaconTests`, `CanaryTests`, `CollectResult`, `Harness`, `NativeBeaconTests`, `Report`, `RulePackTests`, `RuleResult`. Core file: `ww/validate.py` (21 symbols). Documented purpose: Autor: Gris Iscomeback Correo electrónico: grisiscomeback[at]gmail[dot]com Fecha de creación: xx/xx/xxxx Licencia: GPL v3  Descripción:.

## Files

### `tests` (7 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/mutation.py` | py | testing | 3 | yes |
| `tests/run_all.sh` | sh | testing | 0 | no |
| `tests/t_ww.py` | py | testing | 19 | yes |

### `ww` (5 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `ww/collector.py` | py | utility | 6 | yes |
| `ww/manifest.py` | py | utility | 12 | yes |
| `ww/report.py` | py | utility | 4 | yes |

### `.` (3 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `app.py` | py | utility | 0 | yes |
| `deploy.sh` | sh | utility | 1 | yes |
| `install.sh` | sh | utility | 0 | no |

### `scenarios/S09_frosty_bridge` (2 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `scenarios/S09_frosty_bridge/component.py` | py | presentation | 5 | yes |
| `scenarios/S09_frosty_bridge/driver.py` | py | infrastructure | 0 | yes |

### `core` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `core/ww_jump.S` | S | utility | 1 | no |

### `oracle` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `oracle/canary.py` | py | utility | 3 | yes |

### `rules/volatility` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `rules/volatility/ww_cvm_scan.py` | py | business_logic | 5 | yes |

### `scenarios/S01_compile_on_victim` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `scenarios/S01_compile_on_victim/payload.c` | c | utility | 1 | no |

### `scenarios/S02_encrypted_tasking` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `scenarios/S02_encrypted_tasking/payload.c` | c | utility | 1 | no |

### `scenarios/S10_benign_jit` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `scenarios/S10_benign_jit/driver.py` | py | infrastructure | 0 | yes |

### `scenarios/_template` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `scenarios/_template/payload.c` | c | presentation | 1 | no |

### `scripts` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `scripts/release.sh` | sh | utility | 0 | no |

### `tools` (1 files)

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tools/ww_morph.c` | c | utility | 2 | no |

*... and 6 more files in this community.*


## Key Symbols

- `ww_elf_jump` (function, `core/ww_jump.S:4`)
- `ensure_pkg` (function, `deploy.sh:22`) - Install or update one package (best effort: works offline with current versions, on PEP 668 systems,
- `new_canary` (function, `oracle/canary.py:13`) `def new_canary(scenario, profile, nonce)` - Build one canary token: WW-CANARY-<scenario>-<profile>-<nonce8>.
- `extract` (function, `oracle/canary.py:19`) `def extract(text)` - Return every canary-looking token in text, deduplicated, in order.
- `validate` (function, `oracle/canary.py:29`) `def validate(token)` - Check the frozen contract shape (uppercase scenario/profile, hex nonce).
- `WWCvmScan` (class, `rules/volatility/ww_cvm_scan.py:20`) `class WWCvmScan(PluginInterface)` - Scan process address spaces for CVM v2 module magic.
- `get_requirements` (method, `rules/volatility/ww_cvm_scan.py:27`) `def get_requirements(cls)`
- `_scan_process` (method, `rules/volatility/ww_cvm_scan.py:39`) `def _scan_process(self, proc)`
- `_generator` (method, `rules/volatility/ww_cvm_scan.py:54`) `def _generator(self)`
- `run` (method, `rules/volatility/ww_cvm_scan.py:66`) `def run(self)`
- `main` (function, `scenarios/S01_compile_on_victim/payload.c:4`) `int main(void)`
- `main` (function, `scenarios/S02_encrypted_tasking/payload.c:4`) `int main(void)`
- `morph` (function, `scenarios/S09_frosty_bridge/component.py:25`) `def morph(text, guid)`
- `jline` (function, `scenarios/S09_frosty_bridge/component.py:30`) `def jline()`
- `_recv` (function, `scenarios/S09_frosty_bridge/component.py:34`) `def _recv(conn)`
- `main` (function, `scenarios/S09_frosty_bridge/component.py:46`) `def main(role, name, guid)`
- `note` (function, `scenarios/S09_frosty_bridge/component.py:53`) `def note(kind, payload)`
- `main` (function, `scenarios/_template/payload.c:4`) `int main(void)`
- `clear_pycache` (function, `tests/mutation.py:70`) `def clear_pycache()`
- `run` (function, `tests/mutation.py:78`) `def run(cmd)`
- `main` (function, `tests/mutation.py:84`) `def main()`
- `write_exe` (function, `tests/t_ww.py:75`) `def write_exe(path, text)`
- `build_fixtures` (function, `tests/t_ww.py:80`) `def build_fixtures(work)`
- `Harness` (class, `tests/t_ww.py:117`) `class Harness`
- `__init__` (method, `tests/t_ww.py:118`) `def __init__(self)`
- `cleanup` (method, `tests/t_ww.py:123`) `def cleanup(self)`
- `run` (method, `tests/t_ww.py:126`) `def run(self, tag, profile, c_mode, source, cvm, fake_cvm, bof)`
- `check` (method, `tests/t_ww.py:173`) `def check(self, name, cond, detail)`
- `t1_gate_lost` (method, `tests/t_ww.py:176`) `def t1_gate_lost(self)`
- `t2_regions` (method, `tests/t_ww.py:185`) `def t2_regions(self)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 0
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 6 (strength 0.5): Inferred shared context (layer utility) with no import path between community 0 (core: ww_beacon) and community 6 (orphans).
- [INFERRED] shares_context community 1 <-> 6 (strength 0.5): Inferred shared context (language py) with no import path between community 1 (ww: __init__) and community 6 (orphans).
- [INFERRED] shares_context community 2 <-> 6 (strength 0.5): Inferred shared context (layer utility) with no import path between community 2 (core: ww_launch) and community 6 (orphans).
- [INFERRED] shares_context community 3 <-> 6 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 3 (ww: cli) and community 6 (orphans).
- [INFERRED] shares_context community 4 <-> 6 (strength 0.5): Inferred shared context (layer utility) with no import path between community 4 (core: ww_slot) and community 6 (orphans).
- [INFERRED] shares_context community 5 <-> 6 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 5 (ww: hostctl) and community 6 (orphans).

## Risks

- [taint high] `scenarios/S09_frosty_bridge/driver.py` -> `scenarios/S09_frosty_bridge/driver.py` via `subprocess` (0 hops)
- [taint high] `tests/mutation.py` -> `tests/mutation.py` via `subprocess` (0 hops)
- [taint high] `tests/t_ww.py` -> `tests/t_ww.py` via `subprocess` (0 hops)
- [taint high] `tests/test_c_beacon.py` -> `tests/test_c_beacon.py` via `subprocess` (0 hops)
- [taint high] `tests/test_canary.py` -> `tests/test_canary.py` via `subprocess` (0 hops)
- [taint high] `tests/test_native_beacon.py` -> `tests/test_native_beacon.py` via `subprocess` (0 hops)
- [taint medium] `tests/test_rules.py` -> `tests/test_rules.py` via `compile` (0 hops)
- [taint high] `ww/collector.py` -> `ww/collector.py` via `subprocess` (0 hops)
- [taint high] `ww/manifest.py` -> `ww/manifest.py` via `subprocess` (0 hops)
- [dataflow UNCHECKED_ALLOC] `scenarios/S09_frosty_bridge/component.py:51` `main` `log`: Result of allocator stored in `log` is never checked against NULL.
- [dataflow UNCHECKED_ALLOC] `scenarios/S09_frosty_bridge/component.py:70` `note` `srv`: Result of allocator stored in `srv` is never checked against NULL.
- [dataflow UNCHECKED_ALLOC] `scenarios/S09_frosty_bridge/component.py:99` `note` `conn`: Result of allocator stored in `conn` is never checked against NULL.
- [dataflow UNCHECKED_ALLOC] `tests/test_c_beacon.py:21` `setUp` `s`: Result of allocator stored in `s` is never checked against NULL.

## Open Questions

- Why do 11 file(s) lack file-level docs (e.g. `core/ww_jump.S`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `scenarios/S09_frosty_bridge/driver.py` still required, or can it be isolated?
- What would break if the most connected file in orphans changed?
- Should orphans be split, given cohesion 0.00?

## Sources

- `app.py`
- `core/ww_jump.S`
- `deploy.sh`
- `install.sh`
- `oracle/canary.py`
- `rules/volatility/ww_cvm_scan.py`
- `scenarios/S01_compile_on_victim/payload.c`
- `scenarios/S02_encrypted_tasking/payload.c`
- `scenarios/S09_frosty_bridge/component.py`
- `scenarios/S09_frosty_bridge/driver.py`
- `scenarios/S10_benign_jit/driver.py`
- `scenarios/_template/payload.c`
- `scripts/release.sh`
- `tests/mutation.py`
- `tests/run_all.sh`
- `tests/t_ww.py`
- `tests/test_c_beacon.py`
- `tests/test_canary.py`
- `tests/test_native_beacon.py`
- `tests/test_rules.py`
- *... and 6 more*
