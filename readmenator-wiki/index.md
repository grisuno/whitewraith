# Second Brain

*Last synthesized: 2026-12-13 | 52 files | 7 concept pages | offline, zero tokens*

> Raw sources -> readmenator wiki -> links (Karpathy LLM Wiki Pattern, deterministic).
> Start here, then open one community page. Prefer grep over full reads.

## Vault Overview

The codebase centres on `ww_beacon.c`, `ww_launch.c`, `ww_crypto.h`. Architecturally it is 5 layers, dominant utility (35 files) across 7 import-based communities. Recorded risk surface: 0 security findings and 0 dependency cycles.

Surprising tissue lives between core: ww_beacon, core: ww_launch, ww: __init__: 2 extracted cross-community imports and 18 inferred bridges. Follow `connections.json` sorted by strength before refactoring.

Open work clusters around documentation (35% file coverage), 0 security findings, 17 taint paths, and 5 suggested exploration questions in `queries.md`.

## Stats

| Metric | Value |
|--------|-------|
| Files | 52 |
| Symbols | 408 |
| Resolved imports | 32 |
| Languages | c, h, py, sh |
| Communities | 7 |
| Doc coverage | 35% (18/52 files) |
| Security findings | 0 |
| Estimated read cost | ~3539 tokens (chars/4, offline so $0) |

## Reading Order

1. Skim Stats and God Nodes below for blast radius.
2. Open the largest community page first, then follow Connections.
3. Use `queries.md` for the next question; log the answer there.

```
grep -rn '<keyword>' index.md community_*.md
readmenator query "<question>" --target whitewraith
```

## Concept Wiki

- [core: ww_beacon (10 files, cohesion 0.86)](./community_0_core_ww_beacon.md)
- [core: ww_launch (7 files, cohesion 0.88)](./community_1_core_ww_launch.md)
- [ww: __init__ (4 files, cohesion 1.00)](./community_2_ww_init.md)
- [core: ww_slot (3 files, cohesion 0.67)](./community_3_core_ww_slot.md)
- [ww: cli (3 files, cohesion 1.00)](./community_4_ww_cli.md)
- [ww: hostctl (2 files, cohesion 1.00)](./community_5_ww_hostctl.md)
- [orphans (23 files, cohesion 0.00)](./community_6_orphans.md)

## God Nodes

| File | Score |
|------|-------|
| `core/ww_beacon.c` | 14.6 |
| `core/ww_launch.c` | 10.6 |
| `core/ww_crypto.h` | 9.1 |
| `core/ww_io.h` | 8.5 |
| `core/ww_loader.h` | 6.9 |

## Strongest Connections

- 0 -> 1: depends_on (strength 0.9, EXTRACTED)
- 0 -> 3: depends_on (strength 0.9, EXTRACTED)
- 0 -> 4: shares_context (strength 0.5, INFERRED)
- 0 -> 5: shares_context (strength 0.5, INFERRED)
- 0 -> 6: shares_context (strength 0.5, INFERRED)
- 1 -> 4: shares_context (strength 0.5, INFERRED)
- 1 -> 5: shares_context (strength 0.5, INFERRED)
- 1 -> 6: shares_context (strength 0.5, INFERRED)
- 2 -> 4: shares_context (strength 0.5, INFERRED)
- 2 -> 5: shares_context (strength 0.5, INFERRED)

## Navigation Tips

- Obsidian Graph View works: every community page links back here.
- `connections.json` is machine-readable for GraphRAG pipelines.
- `REPORT.md` states what was extracted vs inferred and current limits.
- Regenerate offline: `readmenator . --rebuild` (no network, no tokens).
