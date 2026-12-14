# ww: __init__

*Community 1 | 9 files | cohesion 0.89*

## Definition

This community groups 9 file(s) rooted at `tests` with dominant language py (cohesion 0.89). Central symbols: `BenignSemanticsTests`, `CollectorTests`, `Handler`, `LazyC2LinkTests`, `ManifestTests`, `MockLazyC2ServerTests`, `ReportTests`, `RunnerYamlTests`. Core file: `tests/bdd.py` (21 symbols). Documented purpose: Minimal stdlib BDD runner: Gherkin features + regex step registry.  No external framework: the repo is stdlib-first (see CLAUDE.md)..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/bdd.py` | py | testing | 21 | yes |
| `tests/test_collector.py` | py | testing | 4 | no |
| `tests/test_lazyc2_link.py` | py | testing | 9 | no |
| `tests/test_manifest.py` | py | testing | 7 | no |
| `tests/test_report.py` | py | testing | 3 | no |
| `tests/test_runner.py` | py | testing | 4 | no |
| `tests/test_tasking.py` | py | testing | 10 | no |
| `tests/test_validate.py` | py | testing | 6 | no |
| `ww/__init__.py` | py | utility | 0 | yes |

## Key Symbols

- `step` (function, `tests/bdd.py:26`) `def step(pattern)`
- `deco` (function, `tests/bdd.py:27`) `def deco(fn)`
- `find_step` (function, `tests/bdd.py:34`) `def find_step(text)`
- `_payload` (function, `tests/bdd.py:45`) `def _payload(n)`
- `_pack` (function, `tests/bdd.py:51`) `def _pack(mode)`
- `_pack_nokey` (function, `tests/bdd.py:56`) `def _pack_nokey(mode)`
- `_unpack_same` (function, `tests/bdd.py:65`) `def _unpack_same()`
- `_pack_failed` (function, `tests/bdd.py:70`) `def _pack_failed()`
- `_valid_frame` (function, `tests/bdd.py:76`) `def _valid_frame()`
- `_truncate` (function, `tests/bdd.py:81`) `def _truncate(n)`
- `_unpack_fails` (function, `tests/bdd.py:86`) `def _unpack_fails()`
- `_gen_canary` (function, `tests/bdd.py:95`) `def _gen_canary(scenario, profile)`
- `_canary_ok` (function, `tests/bdd.py:100`) `def _canary_ok()`
- `_candidate` (function, `tests/bdd.py:105`) `def _candidate(value)`
- `_canary_rejected` (function, `tests/bdd.py:110`) `def _canary_rejected()`
- `_toolchain` (function, `tests/bdd.py:115`) `def _toolchain()`
- `_core` (function, `tests/bdd.py:121`) `def _core()`
- `_unknown_opt` (function, `tests/bdd.py:127`) `def _unknown_opt()`
- `run_feature` (function, `tests/bdd.py:139`) `def run_feature(path)`
- `flush` (function, `tests/bdd.py:145`) `def flush()`
- `main` (function, `tests/bdd.py:187`) `def main()`
- `CollectorTests` (class, `tests/test_collector.py:20`) `class CollectorTests(TestCase)`
- `test_parse_strace_events` (method, `tests/test_collector.py:21`) `def test_parse_strace_events(self)`
- `test_openat_outside_run_dir_is_ignored` (method, `tests/test_collector.py:35`) `def test_openat_outside_run_dir_is_ignored(self)`
- `test_backed_from_fd` (method, `tests/test_collector.py:40`) `def test_backed_from_fd(self)`
- `LazyC2LinkTests` (class, `tests/test_lazyc2_link.py:13`) `class LazyC2LinkTests(TestCase)`
- `test_envelope_roundtrip` (method, `tests/test_lazyc2_link.py:14`) `def test_envelope_roundtrip(self)`
- `test_envelope_matches_lazyc2_wire_format` (method, `tests/test_lazyc2_link.py:20`) `def test_envelope_matches_lazyc2_wire_format(self)`
- `test_key_loading` (method, `tests/test_lazyc2_link.py:36`) `def test_key_loading(self)`
- `MockLazyC2ServerTests` (class, `tests/test_lazyc2_link.py:48`) `class MockLazyC2ServerTests(TestCase)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 8
- Cross-boundary resolved imports (EXTRACTED): 1

## Connections

- [EXTRACTED] depends_on community 3 <-> 1 (strength 0.9): Extracted import edge crosses communities: tests/spec_check.py imports ww/__init__.py.
- [INFERRED] shares_context community 1 <-> 5 (strength 0.5): Inferred shared context (language py) with no import path between community 1 (ww: __init__) and community 5 (ww: hostctl).
- [INFERRED] shares_context community 1 <-> 6 (strength 0.5): Inferred shared context (language py) with no import path between community 1 (ww: __init__) and community 6 (orphans).

## Risks

- [taint high] `tests/bdd.py` -> `tests/bdd.py` via `subprocess` (0 hops)
- [taint high] `tests/bdd.py` -> `ww/__init__.py` via `subprocess` (1 hops)
- [taint high] `tests/test_tasking.py` -> `tests/test_tasking.py` via `subprocess` (0 hops)
- [taint high] `tests/test_tasking.py` -> `ww/__init__.py` via `subprocess` (1 hops)

## Open Questions

- Why do 7 file(s) lack file-level docs (e.g. `tests/test_collector.py`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `tests/bdd.py` still required, or can it be isolated?
- What would break if the most connected file in ww: __init__ changed?
- Should ww: __init__ be split, given cohesion 0.89?

## Sources

- `tests/bdd.py`
- `tests/test_collector.py`
- `tests/test_lazyc2_link.py`
- `tests/test_manifest.py`
- `tests/test_report.py`
- `tests/test_runner.py`
- `tests/test_tasking.py`
- `tests/test_validate.py`
- `ww/__init__.py`
