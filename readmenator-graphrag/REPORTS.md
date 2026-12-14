# GraphRAG Community Reports

Entities: 661 | Relationships: 1542 | Communities: 7 | Themes: 4 | Text units: 496

Query with `readmenator . ask "<question>"` (local: BM25 + Personalized PageRank; global: map-reduce over these reports) or the MCP tool `readmenator.graphrag`.

## Project overview (`root`, root, rating 7.0)

61 files in 7 communities and 4 themes. Highest-impact communities: unassigned files (7.0), ww: __init__ (4.4), core: ww_beacon (4.0). God nodes: ww/__init__.py, core/ww_beacon.c, core/ww_launch.c, core/ww_crypto.h, core/ww_io.h.

- [unassigned files] rating 7.0: `app.py` ranks 1 by PageRank, 0 importers, 0 symbols: Autor: Gris Iscomeback Correo electrónico: grisiscomeback[at]gmail[dot]com Fecha de creación: xx/xx/xxxx Licencia: GPL v3  Descripción:
- [ww: __init__] rating 4.4: `ww/__init__.py` ranks 1 by PageRank, 9 importers, 0 symbols: WhiteWraith: differential-detection research harness.
- [core: ww_beacon] rating 4.0: `core/ww_crypto.h` ranks 1 by PageRank, 4 importers, 11 symbols.
- [core: ww_launch] rating 2.8: `core/ww_lzss.h` ranks 1 by PageRank, 3 importers, 4 symbols.
- [ww: cli] rating 1.7: `ww/lazyc2_link.py` ranks 1 by PageRank, 6 importers, 14 symbols: lazyc2 protocol client: AES-256-CFB envelope, /command/{id} GET poll and POST report.
- [core: ww_slot] rating 1.3: `core/ww_slot.h` ranks 1 by PageRank, 3 importers, 9 symbols.
- [ww: hostctl] rating 0.8: `ww/hostctl.py` ranks 1 by PageRank, 1 importers, 13 symbols: Resident CVM host client.
- Key entities: file:ww/validate.py, file:tests/t_ww.py, file:tests/bdd.py, file:tests/test_lazyc2_link.py, file:core/ww_beacon.c, file:core/ww_crypto.c
- Children: t0, t1, t2, t3
- Root rating = highest community rating.

## unassigned files (`t0`, theme, rating 7.0)

Theme of 1 communities and 26 files: unassigned files (26 files, rating 7.0).

- [unassigned files] `app.py` ranks 1 by PageRank, 0 importers, 0 symbols: Autor: Gris Iscomeback Correo electrónico: grisiscomeback[at]gmail[dot]com Fecha de creación: xx/xx/xxxx Licencia: GPL v3  Descripción:
- [unassigned files] `core/ww_jump.S` ranks 2 by PageRank, 0 importers, 1 symbols.
- Key entities: file:ww/validate.py, file:tests/t_ww.py
- Children: c6
- Theme rating = highest child community rating.

## ww: __init__ + ww: cli (`t2`, theme, rating 4.4)

Theme of 2 communities and 13 files: ww: __init__ (9 files, rating 4.4); ww: cli (4 files, rating 1.7).

- [ww: __init__] `ww/__init__.py` ranks 1 by PageRank, 9 importers, 0 symbols: WhiteWraith: differential-detection research harness.
- [ww: __init__] `tests/bdd.py` ranks 2 by PageRank, 0 importers, 21 symbols: Minimal stdlib BDD runner: Gherkin features + regex step registry.
- [ww: cli] `ww/lazyc2_link.py` ranks 1 by PageRank, 6 importers, 14 symbols: lazyc2 protocol client: AES-256-CFB envelope, /command/{id} GET poll and POST report.
- [ww: cli] `ww/runner.py` ranks 2 by PageRank, 1 importers, 14 symbols: Scenario runner: tasking -> launcher -> collector -> signed oracle manifest.
- Key entities: file:tests/bdd.py, file:tests/test_lazyc2_link.py, file:ww/lazyc2_link.py, file:ww/runner.py
- Children: c1, c3
- Theme rating = highest child community rating.

## core: ww_beacon + core: ww_launch +1 (`t1`, theme, rating 4.0)

Theme of 3 communities and 20 files: core: ww_beacon (10 files, rating 4.0); core: ww_launch (7 files, rating 2.8); core: ww_slot (3 files, rating 1.3).

- [core: ww_beacon] `core/ww_crypto.h` ranks 1 by PageRank, 4 importers, 11 symbols.
- [core: ww_beacon] `core/ww_io.h` ranks 2 by PageRank, 4 importers, 5 symbols.
- [core: ww_launch] `core/ww_lzss.h` ranks 1 by PageRank, 3 importers, 4 symbols.
- [core: ww_launch] `core/ww_loader.h` ranks 2 by PageRank, 3 importers, 9 symbols.
- [core: ww_slot] `core/ww_slot.h` ranks 1 by PageRank, 3 importers, 9 symbols.
- [core: ww_slot] `core/ww_host.c` ranks 2 by PageRank, 0 importers, 7 symbols.
- Key entities: file:core/ww_beacon.c, file:core/ww_crypto.c, file:core/ww_launch.c, file:core/ww_loader.c, file:core/ww_slot.c, file:core/ww_slot.h
- Children: c0, c2, c4
- Theme rating = highest child community rating.

## ww: hostctl (`t3`, theme, rating 0.8)

Theme of 1 communities and 2 files: ww: hostctl (2 files, rating 0.8).

- [ww: hostctl] `ww/hostctl.py` ranks 1 by PageRank, 1 importers, 13 symbols: Resident CVM host client.
- [ww: hostctl] `tests/test_host.py` ranks 2 by PageRank, 0 importers, 2 symbols.
- Key entities: file:ww/hostctl.py, sym:ww/hostctl.py::list@75
- Children: c5
- Theme rating = highest child community rating.

## unassigned files (`c6`, community, rating 7.0)

26 files under tests (py 17, c 4, sh 4, S 1), mostly utility. Core file app.py (PageRank 0.0122, imported by 0 files): Autor: Gris Iscomeback Correo electrónico: grisiscomeback[at]gmail[dot]com Fecha de creación: xx/xx/xxxx Licencia: GPL v3  Descripción: Key abstractions: ww_elf_jump, ensure_pkg, new_canary, extract, validate, WWCvmScan.

- `app.py` ranks 1 by PageRank, 0 importers, 0 symbols: Autor: Gris Iscomeback Correo electrónico: grisiscomeback[at]gmail[dot]com Fecha de creación: xx/xx/xxxx Licencia: GPL v3  Descripción:
- `core/ww_jump.S` ranks 2 by PageRank, 0 importers, 1 symbols.
- `deploy.sh` ranks 3 by PageRank, 0 importers, 1 symbols: one-liner deploy via deploynator (generic per-repo script).
- Hotspot `ww/validate.py`: 21 symbols, 10 connections (score 0.39).
- Hotspot `tests/t_ww.py`: 19 symbols, 8 connections (score 0.33).
- Taint: 9 paths reach this group via compile, subprocess.
- Dataflow: 4 INFERRED issues (first: UNCHECKED_ALLOC in main).
- Key entities: file:ww/validate.py, file:tests/t_ww.py, file:ww/tasking.py, file:ww/manifest.py, file:rules/volatility/ww_cvm_scan.py, file:tests/test_rules.py, file:tests/test_native_beacon.py, file:tests/test_c_beacon.py
- Rating 7.0/10 = 7 x PageRank share 1.00 + 3 x risk 0.00. Internal imports: 0.

## ww: __init__ (`c1`, community, rating 4.4)

9 files under tests (py 9), mostly testing. Core file ww/__init__.py (PageRank 0.1006, imported by 9 files): WhiteWraith: differential-detection research harness. Key abstractions: step, deco, find_step, run_feature, flush, main. Used by ww: cli (1).

- `ww/__init__.py` ranks 1 by PageRank, 9 importers, 0 symbols: WhiteWraith: differential-detection research harness.
- `tests/bdd.py` ranks 2 by PageRank, 0 importers, 21 symbols: Minimal stdlib BDD runner: Gherkin features + regex step registry.
- `tests/test_collector.py` ranks 3 by PageRank, 0 importers, 4 symbols.
- Hotspot `tests/bdd.py`: 21 symbols, 11 connections (score 0.41).
- Hotspot `tests/test_lazyc2_link.py`: 9 symbols, 13 connections (score 0.35).
- Taint: 4 paths reach this group via subprocess.
- Key entities: file:tests/bdd.py, file:tests/test_lazyc2_link.py, file:tests/test_tasking.py, sym:tests/bdd.py::step@26, file:tests/test_manifest.py, file:tests/test_validate.py, file:tests/test_runner.py, file:ww/__init__.py
- Rating 4.4/10 = 7 x PageRank share 0.62 + 3 x risk 0.00. Internal imports: 8.

## core: ww_beacon (`c0`, community, rating 4.0)

10 files under core (c 6, h 4), mostly utility. Core file core/ww_crypto.h (PageRank 0.0348, imported by 4 files). Key abstractions: WW_CRYPTO_H, ww_hex_decode, ww_b64_encode, ww_b64_decode, ww_xor_apply, ww_key_load. Depends on core: ww_launch (1), core: ww_slot (1).

- `core/ww_crypto.h` ranks 1 by PageRank, 4 importers, 11 symbols.
- `core/ww_io.h` ranks 2 by PageRank, 4 importers, 5 symbols.
- `core/ww_http.h` ranks 3 by PageRank, 2 importers, 3 symbols.
- Hotspot `core/ww_beacon.c`: 27 symbols, 28 connections (score 0.82).
- Hotspot `core/ww_crypto.c`: 14 symbols, 11 connections (score 0.35).
- Dataflow: 3 INFERRED issues (first: DEAD_STORE in run_ld).
- Surprising bridge: ww_crypto.c <-> ww_lzss.c (6 hops across communities).
- Key entities: file:core/ww_beacon.c, file:core/ww_crypto.c, file:core/ww_crypto.h, file:core/ww_http.c, file:tools/ww_mock_c2.c, file:core/ww_pipeline.c, file:core/ww_io.c, file:core/ww_io.h
- Rating 4.0/10 = 7 x PageRank share 0.57 + 3 x risk 0.00. Internal imports: 12.

## core: ww_launch (`c2`, community, rating 2.8)

7 files under core (c 4, h 3), mostly utility. Core file core/ww_lzss.h (PageRank 0.0313, imported by 3 files). Key abstractions: WW_LZSS_H, ww_lzss_encode, ww_lzss_decode, ww_lzss_scrub, ww_bof_ctx, WW_LOADER_H. Used by core: ww_beacon (1).

- `core/ww_lzss.h` ranks 1 by PageRank, 3 importers, 4 symbols.
- `core/ww_loader.h` ranks 2 by PageRank, 3 importers, 9 symbols.
- `core/ww_tasking.h` ranks 3 by PageRank, 2 importers, 6 symbols.
- Hotspot `core/ww_launch.c`: 48 symbols, 23 connections (score 0.89).
- Hotspot `core/ww_loader.c`: 18 symbols, 14 connections (score 0.45).
- Dataflow: 3 INFERRED issues (first: UNCHECKED_ALLOC in run_bof).
- Surprising bridge: ww_crypto.c <-> ww_lzss.c (6 hops across communities).
- Key entities: file:core/ww_launch.c, file:core/ww_loader.c, file:core/ww_lzss.c, file:core/ww_loader.h, file:core/ww_tasking.h, file:core/ww_tasking.c, file:core/ww_lzss.h, sym:core/ww_lzss.c::EI@5
- Rating 2.8/10 = 7 x PageRank share 0.41 + 3 x risk 0.00. Internal imports: 7.

## ww: cli (`c3`, community, rating 1.7)

4 files under ww (py 4), mostly utility. Core file ww/lazyc2_link.py (PageRank 0.0374, imported by 6 files): lazyc2 protocol client: AES-256-CFB envelope, /command/{id} GET poll and POST report. Key abstractions: LazyC2Link, encrypt, decrypt, load_key, load_rat_key, poll. Depends on ww: __init__ (1).

- `ww/lazyc2_link.py` ranks 1 by PageRank, 6 importers, 14 symbols: lazyc2 protocol client: AES-256-CFB envelope, /command/{id} GET poll and POST report.
- `ww/runner.py` ranks 2 by PageRank, 1 importers, 14 symbols: Scenario runner: tasking -> launcher -> collector -> signed oracle manifest.
- `tests/spec_check.py` ranks 3 by PageRank, 0 importers, 2 symbols: SDD checks: the specs in docs/ and the schema must match the implementation.
- Hotspot `ww/lazyc2_link.py`: 14 symbols, 24 connections (score 0.63).
- Hotspot `ww/runner.py`: 14 symbols, 20 connections (score 0.55).
- Taint: 6 paths reach this group via subprocess, urllib.request.
- Key entities: file:ww/lazyc2_link.py, file:ww/runner.py, file:ww/cli.py, sym:ww/runner.py::run_profile@154, file:tests/spec_check.py, sym:ww/runner.py::run_host_scenario@258, sym:ww/runner.py::_fallback_yaml@59, sym:ww/runner.py::run_benign_scenario@323
- Rating 1.7/10 = 7 x PageRank share 0.25 + 3 x risk 0.00. Internal imports: 7.

## core: ww_slot (`c4`, community, rating 1.3)

3 files under core (c 2, h 1), mostly utility. Core file core/ww_slot.h (PageRank 0.0348, imported by 3 files). Key abstractions: ww_slot, WW_SLOT_H, WW_MAX_SLOTS, ww_slot_find, ww_slot_load, ww_slot_call. Used by core: ww_beacon (1).

- `core/ww_slot.h` ranks 1 by PageRank, 3 importers, 9 symbols.
- `core/ww_host.c` ranks 2 by PageRank, 0 importers, 7 symbols.
- `core/ww_slot.c` ranks 3 by PageRank, 0 importers, 15 symbols.
- Hotspot `core/ww_slot.c`: 15 symbols, 5 connections (score 0.23).
- Hotspot `core/ww_host.c`: 7 symbols, 8 connections (score 0.23).
- Surprising bridge: ww_host.c <-> ww_lzss.c (6 hops across communities).
- Key entities: file:core/ww_slot.c, file:core/ww_slot.h, file:core/ww_host.c, sym:core/ww_slot.c::_GNU_SOURCE@2, sym:core/ww_slot.c::call_func@91, sym:core/ww_slot.c::data_r64@46, sym:core/ww_slot.c::data_w64@54, sym:core/ww_slot.c::ensure_guest_stack@60
- Rating 1.3/10 = 7 x PageRank share 0.19 + 3 x risk 0.00. Internal imports: 2.

## ww: hostctl (`c5`, community, rating 0.8)

2 files under tests (py 2), mostly testing. Core file ww/hostctl.py (PageRank 0.0226, imported by 1 files): Resident CVM host client. Key abstractions: CvmHostError, CvmHost, start, request, load, call.

- `ww/hostctl.py` ranks 1 by PageRank, 1 importers, 13 symbols: Resident CVM host client.
- `tests/test_host.py` ranks 2 by PageRank, 0 importers, 2 symbols.
- Hotspot `ww/hostctl.py`: 13 symbols, 5 connections (score 0.22).
- Hotspot `tests/test_host.py`: 2 symbols, 6 connections (score 0.15).
- Taint: 1 paths reach this group via subprocess.
- Key entities: file:ww/hostctl.py, sym:ww/hostctl.py::list@75, sym:ww/hostctl.py::request@54, file:tests/test_host.py, sym:tests/test_host.py::test_compile_from_wwt1_and_resident_state@27, sym:ww/hostctl.py::start@33, sym:ww/hostctl.py::compile_cvm@103, sym:ww/hostctl.py::_read@47
- Rating 0.8/10 = 7 x PageRank share 0.11 + 3 x risk 0.00. Internal imports: 1.
