# Project Memory

> Cross-session context for agents. Sections 1-6 are regenerated from the source tree with zero LLM tokens: declared rules are quoted verbatim with `file:line`, measured baselines come from the scan. Section 7 is written by agents and humans and is preserved across rebuilds.

Generated from 61 files at commit `7e6da841832f`. Read this first, then `readmenator-wiki/index.md`, then `readmenator . ask "<question>"` for anything specific.

## 1. Purpose and domain

- What it is: WhiteWraith is an open research harness for the *compile-on-victim* class of (`README.md:5`)
- Domain vocabulary (term, files): `run` (15), `load` (14), `source` (12), `key` (11), `pack` (10), `gnu` (10), `report` (9), `payload` (8), `all` (8), `read` (8), `file` (7), `scenarios` (7), `canary` (6), `tasking` (6), `compile` (6)
- Subsystem `core: ww_beacon`: 10 files, core `core/ww_beacon.c`
- Subsystem `ww: __init__`: 9 files, core `ww/__init__.py`: WhiteWraith: differential-detection research harness.
- Subsystem `core: ww_launch`: 7 files, core `core/ww_launch.c`: ww_execveat: if defined(__GLIBC__) && (__GLIBC__ < 2 || (__GLIBC__ == 2 && __GLIBC_MINOR__ < 34))
- Subsystem `ww: cli`: 4 files, core `ww/cli.py`: ww CLI: build, pack, run, validate, report, keygen, verify.
- Subsystem `core: ww_slot`: 3 files, core `core/ww_slot.c`
- Subsystem `ww: hostctl`: 2 files, core `ww/hostctl.py`: Resident CVM host client.
- Business rules that the code cannot show live in section 7: record them there.

## 2. Workflow

Detected commands:
- `python -m pytest -q` (tests/ layout)
- `make all` (Makefile)
- `make beacon` (Makefile)
- `make host` (Makefile)
- `make mock-c2` (Makefile)
- `make tools` (Makefile)
- `make test` (Makefile)
- `make test-spec` (Makefile)
- `make test-unit` (Makefile)
- `make test-bdd` (Makefile)
- `make test-integration` (Makefile)
- `make test-mutation` (Makefile)

Session protocol:
1. Start: read this file, then `readmenator . fresh` (exit 1 means run `readmenator . --rebuild`).
2. Orient: `readmenator-wiki/index.md`; for a question use `readmenator . ask "<question>"` (local = entities + sources, `--global` = community reports).
3. Before editing a file: `grep -n '<file>' readmenator-agent/GOTCHAS.md readmenator-agent/SECURITY.md`.
4. After the change: run the tests above, then `readmenator . --rebuild` so the maps, wiki, and this file stay true.
5. End: record decisions, business rules, and gotchas with `readmenator . remember "<note>" --kind decision`.

## 3. Rules and constraints

Declared:
- **Reuse, no fork.** The compiler (`miniGCC`), linker (`ld`) and VM (`cvm`) (`CLAUDE.md:22`)
- **WWT1 is the only tasking format.** Header `WWT1` + mode + lengths; modes (`CLAUDE.md:24`)
- **Canary contract is frozen** (`CONTRACT.md`, `oracle/canary.py`). (`CLAUDE.md:28`)
- **Manifests are signed** with `ssh-keygen -Y sign -n whitewraith-manifest` (`CLAUDE.md:29`)
- **The oracle is raw truth.** Detection results belong to `ww validate` (`CLAUDE.md:31`)
- **Profiles:** A interpreter, B JIT, C native (`exec` or `reflect`). The (`CLAUDE.md:33`)
- Memory-region dumps (`dump/mem_*.bin`) are capped at 64 KiB around a hit; (`CLAUDE.md:35`)

Measured baseline:
- Security findings at medium or above: 0 (see `readmenator-agent/SECURITY.md`); do not add new ones.
- Dependency cycles: 0; layer violations: 0 (see `readmenator-agent/GOTCHAS.md`).

## 4. Style norms

Declared:
- C: C99 + `_GNU_SOURCE`, no comments unless they encode a non-obvious (`CLAUDE.md:40`)
- Python: 3.11+, stdlib-first; optional deps (`yaml`, `jsonschema`, (`CLAUDE.md:42`)
- Paths in docs are relative to the repo root. (`CLAUDE.md:44`)
- events use `t_mono_ns`: launcher events are CLOCK_MONOTONIC, strace-derived (`CLAUDE.md:45`)

Measured baseline:
- py: 32 files, 246 symbols; docstrings on 9% of symbols; functions snake_case (99%); types PascalCase (100%); median file 99 lines, max 490.
- c: 16 files, 175 symbols; docstrings on 1% of symbols; functions snake_case (100%); types PascalCase (0%); median file 188 lines, max 1194.
- h: 8 files, 51 symbols; docstrings on 0% of symbols; functions snake_case (100%); types PascalCase (0%); median file 22 lines, max 27.
- sh: 4 files, 1 symbols; docstrings on 100% of symbols; functions snake_case (100%); median file 31 lines, max 44.
- Tests: 17 files under tests; follow the existing naming (e.g. `test_c_beacon.py`).

## 5. Minimum deliverables

Declared:
- Sign your commits (`git commit -S`) and any release tag (`git tag -s`). (`CONTRIBUTING.md:135`)
- Not all existing history is signed; verify what you consume with (`CONTRIBUTING.md:136`)
- Manifests are verified separately: (`CONTRIBUTING.md:138`)

Measured baseline:
- Tests pass: `python -m pytest -q`.
- Docstring coverage stays at or above 5%.
- No new security findings at medium or above (current: 0).
- No new dependency cycles (current: 0).
- Files stay under 300 lines where possible (`readmenator . lint`).
- Docs refreshed: `readmenator . --rebuild`, and decisions recorded in section 7.

## 6. Risks to respect

- God nodes (changes ripple widely): `ww/__init__.py`, `core/ww_beacon.c`, `core/ww_launch.c`, `core/ww_crypto.h`, `core/ww_io.h`
- Hotspots (complex and central): `core/ww_launch.c`, `core/ww_beacon.c`, `ww/lazyc2_link.py`, `ww/runner.py`, `core/ww_loader.c`
- Full blast radius: `readmenator-agent/GOTCHAS.md`; findings: `readmenator-agent/SECURITY.md`.

## 7. Session log (preserved across rebuilds)

Append with `readmenator . remember "<note>" --kind <kind> --sem "synonym, synonym"` (kinds: business, decision, rule, workflow, style, deliverable, gotcha, todo, note) or the MCP tool `readmenator.remember`. Record business rules, decisions and their reasons, workflow changes, and anything the next session must not rediscover. `--sem` seeds 3-5 synonyms at write time so `readmenator . recall` finds the note without embeddings.

<!-- readmenator:memory:notes:begin -->
<!-- readmenator:memory:notes:end -->
