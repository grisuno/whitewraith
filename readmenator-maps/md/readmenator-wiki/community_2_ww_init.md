# ww: __init__

*Community 2 | 4 files | cohesion 1.00*

## Definition

This community groups 4 file(s) rooted at `tests` with dominant language py (cohesion 1.00). Central symbols: `Handler`, `LazyC2LinkTests`, `ManifestTests`, `MockLazyC2ServerTests`, `TaskingTests`, `do_POST`, `log_message`, `test_aes_requires_key`. Core file: `tests/test_lazyc2_link.py` (9 symbols). Documented purpose: WhiteWraith: differential-detection research harness..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `tests/test_lazyc2_link.py` | py | testing | 9 | no |
| `tests/test_manifest.py` | py | testing | 5 | no |
| `tests/test_tasking.py` | py | testing | 7 | no |
| `ww/__init__.py` | py | utility | 0 | yes |

## Key Symbols

- `LazyC2LinkTests` (class, `tests/test_lazyc2_link.py:13`) `class LazyC2LinkTests(TestCase)`
- `test_envelope_roundtrip` (method, `tests/test_lazyc2_link.py:14`) `def test_envelope_roundtrip(self)`
- `test_envelope_matches_lazyc2_wire_format` (method, `tests/test_lazyc2_link.py:20`) `def test_envelope_matches_lazyc2_wire_format(self)`
- `test_key_loading` (method, `tests/test_lazyc2_link.py:31`) `def test_key_loading(self)`
- `MockLazyC2ServerTests` (class, `tests/test_lazyc2_link.py:43`) `class MockLazyC2ServerTests(TestCase)`
- `test_report_reaches_lazyc2_wire_protocol` (method, `tests/test_lazyc2_link.py:44`) `def test_report_reaches_lazyc2_wire_protocol(self)`
- `Handler` (class, `tests/test_lazyc2_link.py:52`) `class Handler(BaseHTTPRequestHandler)`
- `do_POST` (method, `tests/test_lazyc2_link.py:53`) `def do_POST(self)`
- `log_message` (method, `tests/test_lazyc2_link.py:61`) `def log_message(self)`
- `ManifestTests` (class, `tests/test_manifest.py:25`) `class ManifestTests(TestCase)`
- `test_minimal_manifest_valid` (method, `tests/test_manifest.py:26`) `def test_minimal_manifest_valid(self)`
- `test_rejects_bad_profile` (method, `tests/test_manifest.py:29`) `def test_rejects_bad_profile(self)`
- `test_rejects_missing_fields` (method, `tests/test_manifest.py:33`) `def test_rejects_missing_fields(self)`
- `test_sign_verify_when_available` (method, `tests/test_manifest.py:37`) `def test_sign_verify_when_available(self)`
- `TaskingTests` (class, `tests/test_tasking.py:17`) `class TaskingTests(TestCase)`
- `test_lzss_roundtrip` (method, `tests/test_tasking.py:18`) `def test_lzss_roundtrip(self)`
- `test_frame_roundtrip_all_modes` (method, `tests/test_tasking.py:24`) `def test_frame_roundtrip_all_modes(self)`
- `test_aes_requires_key` (method, `tests/test_tasking.py:32`) `def test_aes_requires_key(self)`
- `test_bad_magic` (method, `tests/test_tasking.py:36`) `def test_bad_magic(self)`
- `test_truncated` (method, `tests/test_tasking.py:40`) `def test_truncated(self)`
- `test_c_interop_when_built` (method, `tests/test_tasking.py:45`) `def test_c_interop_when_built(self)`

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 3
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py) with no import path between community 2 (ww: __init__) and community 4 (ww: cli).
- [INFERRED] shares_context community 2 <-> 5 (strength 0.5): Inferred shared context (language py) with no import path between community 2 (ww: __init__) and community 5 (ww: hostctl).
- [INFERRED] shares_context community 2 <-> 6 (strength 0.5): Inferred shared context (language py) with no import path between community 2 (ww: __init__) and community 6 (orphans).

## Risks

- [taint high] `tests/test_tasking.py` -> `tests/test_tasking.py` via `subprocess` (0 hops)
- [taint high] `tests/test_tasking.py` -> `ww/__init__.py` via `subprocess` (1 hops)

## Open Questions

- Why do 3 file(s) lack file-level docs (e.g. `tests/test_lazyc2_link.py`)? What purpose do they serve?
- Is the dangerous import `subprocess` in `tests/test_tasking.py` still required, or can it be isolated?
- What would break if the most connected file in ww: __init__ changed?
- Should ww: __init__ be split, given cohesion 1.00?

## Sources

- `tests/test_lazyc2_link.py`
- `tests/test_manifest.py`
- `tests/test_tasking.py`
- `ww/__init__.py`
