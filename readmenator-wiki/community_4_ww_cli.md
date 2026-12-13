# ww: cli

*Community 4 | 3 files | cohesion 1.00*

## Definition

This community groups 3 file(s) rooted at `ww` with dominant language py (cohesion 1.00). Central symbols: `LazyC2Link`, `Scenario`, `__init__`, `_ensure_key`, `_is_sealed`, `_key`, `_load_payload_rat_key`, `_local_ips`. Core file: `ww/cli.py` (15 symbols). Documented purpose: ww CLI: build, pack, run, validate, report, keygen, verify..

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `ww/cli.py` | py | utility | 15 | yes |
| `ww/lazyc2_link.py` | py | utility | 13 | yes |
| `ww/runner.py` | py | utility | 11 | yes |

## Key Symbols

- `_key` (function, `ww/cli.py:21`) `def _key(arg)`
- `_ensure_key` (function, `ww/cli.py:25`) `def _ensure_key(path)`
- `cmd_build` (function, `ww/cli.py:33`) `def cmd_build(args)`
- `cmd_pack` (function, `ww/cli.py:40`) `def cmd_pack(args)`
- `cmd_keygen` (function, `ww/cli.py:49`) `def cmd_keygen(args)`
- `cmd_run` (function, `ww/cli.py:63`) `def cmd_run(args)`
- `cmd_validate` (function, `ww/cli.py:92`) `def cmd_validate(args)`
- `cmd_report` (function, `ww/cli.py:105`) `def cmd_report(args)`
- `cmd_verify` (function, `ww/cli.py:117`) `def cmd_verify(args)`
- `cmd_collect` (function, `ww/cli.py:123`) `def cmd_collect(args)`
- `cmd_lazyc2` (function, `ww/cli.py:132`) `def cmd_lazyc2(args)`
- `cmd_ratkey` (function, `ww/cli.py:142`) `def cmd_ratkey(args)`
- `cmd_cbeacon` (function, `ww/cli.py:152`) `def cmd_cbeacon(argv)`
- `build_parser` (function, `ww/cli.py:169`) `def build_parser()`
- `main` (function, `ww/cli.py:244`) `def main(argv)`
- `encrypt` (function, `ww/lazyc2_link.py:25`) `def encrypt(data, key)`
- `decrypt` (function, `ww/lazyc2_link.py:33`) `def decrypt(body, key)`
- `load_key` (function, `ww/lazyc2_link.py:42`) `def load_key(path)`
- `_is_sealed` (function, `ww/lazyc2_link.py:56`) `def _is_sealed(value)`
- `_load_payload_rat_key` (function, `ww/lazyc2_link.py:60`) `def _load_payload_rat_key(path)` - Resolve rat_key through LazyOwn's load_payload (vault + env overrides).
- `load_rat_key` (function, `ww/lazyc2_link.py:91`) `def load_rat_key(spec)` - Resolve a rat key: literal, @payload.json, or WW_LAZYC2_RAT_KEY.
- `_local_ips` (function, `ww/lazyc2_link.py:115`) `def _local_ips()`
- `LazyC2Link` (class, `ww/lazyc2_link.py:128`) `class LazyC2Link`
- `__init__` (method, `ww/lazyc2_link.py:129`) `def __init__(self, url, client_id, key, key_path, rat_key, verify_tls, timeout)`
- `_request` (method, `ww/lazyc2_link.py:149`) `def _request(self, path, body, method)`
- `poll` (method, `ww/lazyc2_link.py:161`) `def poll(self)` - Fetch and decrypt the next queued command, if any.
- `report` (method, `ww/lazyc2_link.py:171`) `def report(self, command, output, extra)` - Send one report through the classic beacon channel.
- `report_manifest` (method, `ww/lazyc2_link.py:190`) `def report_manifest(self, manifest_path, command)`
- `Scenario` (class, `ww/runner.py:33`) `class Scenario`
- `_simple_yaml` (function, `ww/runner.py:48`) `def _simple_yaml(text)` - Tiny YAML subset loader (scalars, inline lists, nested maps) for scenario.yaml.

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 5
- Cross-boundary resolved imports (EXTRACTED): 0

## Connections

- [INFERRED] shares_context community 0 <-> 4 (strength 0.5): Inferred shared context (layer utility) with no import path between community 0 (core: ww_beacon) and community 4 (ww: cli).
- [INFERRED] shares_context community 1 <-> 4 (strength 0.5): Inferred shared context (layer utility) with no import path between community 1 (core: ww_launch) and community 4 (ww: cli).
- [INFERRED] shares_context community 2 <-> 4 (strength 0.5): Inferred shared context (language py) with no import path between community 2 (ww: __init__) and community 4 (ww: cli).
- [INFERRED] shares_context community 3 <-> 4 (strength 0.5): Inferred shared context (layer utility) with no import path between community 3 (core: ww_slot) and community 4 (ww: cli).
- [INFERRED] shares_context community 4 <-> 5 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 4 (ww: cli) and community 5 (ww: hostctl).
- [INFERRED] shares_context community 4 <-> 6 (strength 0.5): Inferred shared context (language py and layer utility) with no import path between community 4 (ww: cli) and community 6 (orphans).

## Risks

- [taint high] `ww/cli.py` -> `ww/cli.py` via `subprocess` (0 hops)
- [taint high] `ww/cli.py` -> `ww/lazyc2_link.py` via `subprocess` (1 hops)
- [taint medium] `ww/lazyc2_link.py` -> `ww/lazyc2_link.py` via `urllib.request` (0 hops)
- [taint high] `ww/lazyc2_link.py` -> `ww/lazyc2_link.py` via `subprocess` (0 hops)
- [taint high] `ww/runner.py` -> `ww/runner.py` via `subprocess` (0 hops)
- [taint high] `ww/runner.py` -> `ww/lazyc2_link.py` via `subprocess` (1 hops)

## Open Questions

- Is the dangerous import `subprocess` in `ww/cli.py` still required, or can it be isolated?
- What would break if the most connected file in ww: cli changed?
- Should ww: cli be split, given cohesion 1.00?

## Sources

- `ww/cli.py`
- `ww/lazyc2_link.py`
- `ww/runner.py`
