# ww: hostctl

*Community 5 | 2 files | cohesion 1.00*

## Definition

This community groups 2 file(s) rooted at `tests` with dominant language py (cohesion 1.00). Central symbols: `CvmHost`, `CvmHostError`, `ResidentModuleTests`, `__init__`, `_read`, `call`, `compile_cvm`, `drop`. Core file: `ww/hostctl.py` (13 symbols). Documented purpose: Resident CVM host client.  `build/bin/ww_host` keeps compiled CVM modules in memory; this wrapper drives it over a line protocol and compiles C sources to CVM w.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/test_host.py` | py | testing | 2 | no |
| `ww/hostctl.py` | py | utility | 13 | yes |

## Key Symbols

- `ResidentModuleTests` (class, `tests/test_host.py:26`) `class ResidentModuleTests(TestCase)`
- `test_compile_from_wwt1_and_resident_state` (method, `tests/test_host.py:27`) `def test_compile_from_wwt1_and_resident_state(self)`
- `CvmHostError` (class, `ww/hostctl.py:22`) `class CvmHostError(RuntimeError)`
- `CvmHost` (class, `ww/hostctl.py:26`) `class CvmHost` - One long-lived ww_host process; module state survives between calls.
- `__init__` (method, `ww/hostctl.py:29`) `def __init__(self, binary)`
- `start` (method, `ww/hostctl.py:33`) `def start(self)`
- `_read` (method, `ww/hostctl.py:47`) `def _read(self)`
- `request` (method, `ww/hostctl.py:54`) `def request(self, line)`
- `load` (method, `ww/hostctl.py:62`) `def load(self, slot, data)`
- `call` (method, `ww/hostctl.py:65`) `def call(self, slot, func, args)`
- `drop` (method, `ww/hostctl.py:69`) `def drop(self, slot)`
- `jit` (method, `ww/hostctl.py:72`) `def jit(self, slot, enabled)`
- `list` (method, `ww/hostctl.py:75`) `def list(self)`
- `stop` (method, `ww/hostctl.py:89`) `def stop(self)`
- `compile_cvm` (function, `ww/hostctl.py:103`) `def compile_cvm(source, pack, emit)` - Compile C source to CVM in memory; returns the module bytes.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 1
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 5 (strength 0.5): Inferred shared context (layer utility) with no import path between community 0 (core: ww_beacon) and community 5 (ww: hostctl).
- [INFERRED] shares_context community 1 <-> 5 (strength 0.5): Inferred shared context (language py) with no import path between community 1 (ww: __init__) and community 5 (ww: hostctl).
- [INFERRED] shares_context community 2 <-> 5 (strength 0.5): Inferred shared context (layer utility) with no import path between community 2 (core: ww_launch) and community 5 (ww: hostctl).
- [INFERRED] shares_context community 3 <-> 5 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 3 (ww: cli) and community 5 (ww: hostctl).
- [INFERRED] shares_context community 4 <-> 5 (strength 0.5): Inferred shared context (layer utility) with no import path between community 4 (core: ww_slot) and community 5 (ww: hostctl).
- [INFERRED] shares_context community 5 <-> 6 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 5 (ww: hostctl) and community 6 (orphans).

## Risks

- [taint high] `ww/hostctl.py` -> `ww/hostctl.py` via `subprocess` (0 hops)

## Open Questions

- Why do 1 file(s) lack file-level docs (e.g. `tests/test_host.py`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `ww/hostctl.py` still required, or can it be isolated?
- What would break if the most connected file in ww: hostctl changed?
- Should ww: hostctl be split, given cohesion 1.00?

## Sources

- `tests/test_host.py`
- `ww/hostctl.py`
