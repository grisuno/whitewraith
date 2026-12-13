# Gotchas

## God Nodes (high connectivity)

These files have the most connections. Changes here have high blast radius.

- `core/ww_beacon.c` (score: 14.60)
- `ww/__init__.py` (score: 14.00, imported by 7 files)
- `core/ww_launch.c` (score: 10.60)
- `core/ww_crypto.h` (score: 9.10, imported by 4 files)
- `core/ww_io.h` (score: 8.50, imported by 4 files)
- `core/ww_loader.h` (score: 6.90, imported by 3 files)
- `core/ww_slot.h` (score: 6.90, imported by 3 files)
- `core/ww_lzss.h` (score: 6.40, imported by 3 files)
- `core/ww_crypto.c` (score: 5.40)
- `ww/lazyc2_link.py` (score: 5.30, imported by 2 files)

## Blast Radius (change impact)

Editing these files can break the listed number of dependents. Run their tests after any change.

- `ww/__init__.py` -- 7 direct, 7 total dependents
- `core/ww_crypto.h` -- 4 direct, 4 total dependents
- `core/ww_io.h` -- 4 direct, 4 total dependents
- `core/ww_loader.h` -- 3 direct, 3 total dependents
- `core/ww_lzss.h` -- 3 direct, 3 total dependents
- `core/ww_slot.h` -- 3 direct, 3 total dependents
- `ww/lazyc2_link.py` -- 2 direct, 3 total dependents
- `core/ww_http.h` -- 2 direct, 2 total dependents
- `core/ww_pipeline.h` -- 2 direct, 2 total dependents
- `core/ww_tasking.h` -- 2 direct, 2 total dependents

## Hotspots (complexity + centrality)

- `core/ww_launch.c` -- complexity: 1.0, centrality: 0.8, combined: 0.9
- `core/ww_beacon.c` -- complexity: 0.6, centrality: 1.0, combined: 0.8
- `ww/lazyc2_link.py` -- complexity: 0.3, centrality: 0.8, combined: 0.6
- `ww/runner.py` -- complexity: 0.2, centrality: 0.6, combined: 0.5
- `core/ww_loader.c` -- complexity: 0.4, centrality: 0.5, combined: 0.5
- `ww/cli.py` -- complexity: 0.3, centrality: 0.5, combined: 0.4
- `ww/validate.py` -- complexity: 0.4, centrality: 0.4, combined: 0.4
- `core/ww_crypto.c` -- complexity: 0.3, centrality: 0.4, combined: 0.4
- `core/ww_http.c` -- complexity: 0.2, centrality: 0.4, combined: 0.3
- `core/ww_pipeline.c` -- complexity: 0.1, centrality: 0.4, combined: 0.3

## Dataflow Issues (INFERRED, review each lead)

- `core/ww_launch.c:641` `run_bof` [UNCHECKED_ALLOC] `tmp`: Result of allocator stored in `tmp` is never checked against NULL.
- `core/ww_loader.c:472` `ww_elf_load` [DEAD_STORE] `w`: `w` assigned at line 472 but never read afterwards.
- `core/ww_loader.c:385` `ww_elf_load` [UNCHECKED_ALLOC] `base`: Result of allocator stored in `base` is never checked against NULL.
- `core/ww_pipeline.c:60` `run_ld` [DEAD_STORE] `k`: `k` assigned at line 60 but never read afterwards.
- `scenarios/S09_frosty_bridge/component.py:46` `main` [UNCHECKED_ALLOC] `log`: Result of allocator stored in `log` is never checked against NULL.
- `scenarios/S09_frosty_bridge/component.py:65` `note` [UNCHECKED_ALLOC] `srv`: Result of allocator stored in `srv` is never checked against NULL.
- `scenarios/S09_frosty_bridge/component.py:94` `note` [UNCHECKED_ALLOC] `conn`: Result of allocator stored in `conn` is never checked against NULL.
- `tests/test_c_beacon.py:21` `setUp` [UNCHECKED_ALLOC] `s`: Result of allocator stored in `s` is never checked against NULL.
- `tools/ww_mock_c2.c:132` `main` [UNCHECKED_ALLOC] `srv`: Result of allocator stored in `srv` is never checked against NULL.
- `tools/ww_mock_c2.c:171` `main` [UNCHECKED_ALLOC] `b64`: Result of allocator stored in `b64` is never checked against NULL.
