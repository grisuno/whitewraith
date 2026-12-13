# CLAUDE.md - WhiteWraith

Guidance for agents working in this repo.

## Build and test

```sh
make                      # C core -> build/bin/ww_launch
make tools                # minigcc, ld, cvm from $TOOLS (default ~/src_note/c/boot/repo)
bin/ww run --scenario scenarios/S01_compile_on_victim --sign
bin/ww report --scenario S01
bin/ww validate --scenario S01   # exits 1 when any rule FAILs
tests/run_all.sh
```

YARA/Sigma/Suricata binary may be missing on a host: `ww validate` reports
SKIP per engine instead of failing. Never silence a FAIL by widening the
expected list - fix the rule or document the false positive in its meta.

## Architecture invariants

1. **Reuse, no fork.** The compiler (`miniGCC`), linker (`ld`) and VM (`cvm`)
   are consumed from sibling repos, never copied or patched here.
2. **WWT1 is the only tasking format.** Header `WWT1` + mode + lengths; modes
   LZSS (0), AES-256-CFB (1), AES(LZSS) (2). LZSS is Okumura EI=11 EJ=4,
   bit-compatible with `CompressLoader/lzss.c`; AES-CFB is wire-compatible
   with lazyc2 (`b64(IV||ct)` over HTTP, raw `IV||ct` inside WWT1).
3. **Canary contract is frozen** (`CONTRACT.md`, `oracle/canary.py`).
4. **Manifests are signed** with `ssh-keygen -Y sign -n whitewraith-manifest`
   (ed25519). Never edit a manifest after signing.
5. **The oracle is raw truth.** Detection results belong to `ww validate`
   output, not inside the manifest.
6. **Profiles:** A interpreter, B JIT, C native (`exec` or `reflect`). The
   differential matrix only compares identical scenarios across profiles.
7. Memory-region dumps (`dump/mem_*.bin`) are capped at 64 KiB around a hit;
   artifacts (`payload.*`) are complete.

## Conventions

- C: C99 + `_GNU_SOURCE`, no comments unless they encode a non-obvious
  invariant (vendored AES keeps upstream comments).
- Python: 3.11+, stdlib-first; optional deps (`yaml`, `jsonschema`,
  `yara-python`, `cryptography`) must degrade to SKIP, never crash.
- Paths in docs are relative to the repo root.
- events use `t_mono_ns`: launcher events are CLOCK_MONOTONIC, strace-derived
  events are wall-clock deltas from run start (documented in
  `docs/spec/oracle.md`).

<!-- readmenator-agent-kb-link -->
## Project Knowledge Base (MUST read before coding)

Generated offline by [ReadMenator](https://github.com/grisuno/ReadMenator) (zero-token static analysis). Humans: `KNOWLEDGE_BASE.md`.

0. Memory: `cat readmenator-agent/MEMORY.md` (business rules, workflow, constraints, style, done criteria, session log). Record new decisions with `readmenator . remember "<note>" --kind decision`.
1. Freshness: `readmenator . fresh` (exit 1 means stale: run `readmenator . --rebuild`). Without the CLI, compare `git_commit` in `readmenator-agent/MANIFEST.json` with `git log -1`.
2. Orient: `ls *.md readmenator-agent/ readmenator-wiki/`, then read `readmenator-wiki/index.md` (big picture, communities, god nodes).
3. Locate: `grep -n '<keyword>' readmenator-agent/INDEX*.md readmenator-agent/SYMBOLS*.md` before any `glob` over sources; for questions use `readmenator . ask "<question>"` (GraphRAG, `--global` for overviews).
4. Context: `cat readmenator-agent/KB_<subsystem>.md` for the subsystem you touch.
5. Before editing: `grep -n '<file>' readmenator-agent/GOTCHAS.md readmenator-agent/SECURITY.md` (blast radius, cycles, findings).

Also: `API*.md` (public functions, one line each), `ARCHITECTURE*.md` (dependency pairs), `recipes/*.md` (grounded task steps). Large docs are paged as `NAME_p2.md`, so always grep with `NAME*.md`.

    pip install readmenator && readmenator . --rebuild
<!-- /readmenator-agent-kb-link -->
