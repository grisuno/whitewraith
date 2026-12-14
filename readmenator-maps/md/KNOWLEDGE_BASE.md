# Polyglot Codebase Knowledge Graph

> Generated offline by **readmenator**. 61 files, 474 symbols, 356 imports. Supports C, C++, Python, Go, Rust, JS/TS, Java, C#, Shell, PHP, Dart, GDScript, Nim, ASM, Ruby, Swift, Kotlin, Scala, Lua, Elixir.
> No LLMs. No tokens. Pure static analysis. See more [here](https://github.com/grisuno/ReadMenator)

**Start here:** Statistics Dashboard for scope, God Nodes for blast radius, Architecture Reference for per-file API. Agents: prefer `readmenator-agent/INDEX.md` + `SYMBOLS.md`.

**Wiki:** prefer `readmenator-wiki/index.md` for progressive disclosure: one synthesis page per community, `connections.json` with EXTRACTED vs INFERRED confidence, `queries.md` log, `REPORT.md` audit.

**Confidence:** EXTRACTED = parsed from source, INFERRED = heuristic bridge, AMBIGUOUS = reported, never hidden. See `readmenator-wiki/REPORT.md`.

**Total Files Parsed:** 61 | **Total Symbols Extracted:** 474 | **Total Imports:** 356
 | **Resolved Imports:** 40

<!-- ranking_model: v1.0 | weights: {ppr:0.45,auth:0.2,test:0.15,doc:0.1,fresh:0.1} | alpha:0.85 | commit:7e6da84 | date:2026-07-18 -->


## Table of Contents

1. [Statistics Dashboard](#statistics-dashboard)
2. [Architectural Layers](#architectural-layers)
3. [Architecture Overview](#architecture-overview)
4. [Execution Flows](#execution-flows)
5. [Ranked Context](#ranked-context)
6. [God Nodes](#god-nodes)
7. [Community Analysis](#community-analysis)
8. [Surprising Connections](#surprising-connections)
9. [Suggested Questions](#suggested-questions)
10. [Force-Graph Explorer](#force-graph-explorer)
11. [Corpus Analytics](#corpus-analytics)
12. [Taint Propagation Map](#taint-propagation-map)
13. [Hotspot Analysis](#hotspot-analysis)
14. [Change Impact Analysis](#change-impact-analysis)
15. [Suggested Linting Rules](#suggested-linting-rules)
16. [Dataflow Analysis](#dataflow-analysis)
17. [Concept Graph](#concept-graph)
18. [Orphans](#orphans)
19. [Query Recipes](#query-recipes)
20. [Structural Knowledge Map](#structural-knowledge-map)
21. [UML Class Diagram](#uml-class-diagram)
22. [Code Property Graph](#code-property-graph)
23. [Architecture Reference](#architecture-reference)
    - [C (16 files)](#c-16-files)
    - [H (8 files)](#h-8-files)
    - [PY (32 files)](#py-32-files)
    - [S (1 files)](#s-1-files)
    - [SH (4 files)](#sh-4-files)

---

## Statistics Dashboard

| Metric | Value |
|--------|-------|
| Total Files | 61 |
| Total Symbols | 474 |
| Total Imports | 356 |
| Call Edges | 1998 |
| Inheritance Edges | 16 |
| Languages | 5 |
| Avg Symbols/File | 7.8 |
| Avg Imports/File | 5.8 |
| Resolved Imports | 40 |

### Top Files by Import Count (Fan-Out)

| File | Imports | Symbols | Language |
|------|---------|---------|----------|
| `ww_beacon.c` | 22 | 27 | c |
| `ww_launch.c` | 20 | 48 | c |
| `lazyc2_link.py` | 18 | 14 | py |
| `runner.py` | 16 | 14 | py |
| `ww_loader.c` | 13 | 18 | c |
| `test_lazyc2_link.py` | 12 | 9 | py |
| `cli.py` | 11 | 15 | py |
| `ww_http.c` | 10 | 7 | c |
| `bdd.py` | 10 | 21 | py |
| `validate.py` | 10 | 21 | py |

---

## Architectural Layers

Auto-detected from path patterns, naming conventions, and imported frameworks.

| Layer | Files |
|-------|-------|
| utility | 36 |
| testing | 18 |
| presentation | 4 |
| infrastructure | 2 |
| business_logic | 1 |

### utility

- `app.py` (py, 0 symbols)
- `ww_beacon.c` (c, 27 symbols)
- `ww_crypto.c` (c, 14 symbols)
- `ww_crypto.h` (h, 11 symbols)
- `ww_host.c` (c, 7 symbols)
- `ww_io.c` (c, 5 symbols)
- `ww_io.h` (h, 5 symbols)
- `ww_jump.S` (S, 1 symbols)
- `ww_launch.c` (c, 48 symbols)
- `ww_loader.c` (c, 18 symbols)
- `ww_loader.h` (h, 9 symbols)
- `ww_lzss.c` (c, 13 symbols)
- `ww_lzss.h` (h, 4 symbols)
- `ww_pipeline.c` (c, 6 symbols)
- `ww_pipeline.h` (h, 4 symbols)
- *... and 21 more*

### presentation

- `ww_http.c` (c, 7 symbols)
- `ww_http.h` (h, 3 symbols)
- `component.py` (py, 5 symbols)
- `payload.c` (c, 1 symbols)

### business_logic

- `ww_cvm_scan.py` (py, 5 symbols)

### infrastructure

- `driver.py` (py, 0 symbols)
- `driver.py` (py, 0 symbols)

### testing

- `bdd.py` (py, 21 symbols)
- `mutation.py` (py, 3 symbols)
- `run_all.sh` (sh, 0 symbols)
- `spec_check.py` (py, 2 symbols)
- `t_ww.py` (py, 19 symbols)
- `test_c_beacon.py` (py, 6 symbols)
- `test_canary.py` (py, 7 symbols)
- `test_collector.py` (py, 4 symbols)
- `test_host.py` (py, 2 symbols)
- `test_lazyc2_link.py` (py, 9 symbols)
- `test_manifest.py` (py, 7 symbols)
- `test_native_beacon.py` (py, 10 symbols)
- `test_report.py` (py, 3 symbols)
- `test_rules.py` (py, 7 symbols)
- `test_runner.py` (py, 4 symbols)
- *... and 3 more*

---

## Architecture Overview

14 components stacked in 2 dependency tiers (weighted Eades-Lin-Smyth ordering: arrows point from dependent to dependency, top to bottom). Labels are import counts, thick arrows the top quartile; 0 transitively implied edges are omitted. Dashed red arrows are upward dependencies: the smallest set of imports that closes every cycle and breaks the layering. Cyan components hold entry points. Interactive version: `readmenator-apidocs/index.html#/flows`.

```mermaid
flowchart TB
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    subgraph lane_0["Tier 1 - entry / orchestration"]
        direction LR
        n_c0["core: ww_beacon<br/>9 files, 82 symbols<br/>Core / utility"]:::default
        n_d_ww["ww<br/>5 files, 57 symbols<br/>Core / utility"]:::default
        n_d_tools["tools<br/>1 files, 2 symbols<br/>Core / utility"]:::default
        n_d_scripts["scripts<br/>1 files, 0 symbols<br/>Core / utility"]:::default
        n_d_scenarios["scenarios<br/>6 files, 8 symbols<br/>Presentation / entry"]:::default
        n_d_rules["rules<br/>1 files, 5 symbols<br/>Business logic"]:::default
        n_d_oracle["oracle<br/>1 files, 3 symbols<br/>Core / utility"]:::default
        n_d_core["core<br/>1 files, 1 symbols<br/>Core / utility"]:::default
        n_d__root_["(root)<br/>3 files, 1 symbols<br/>Core / utility"]:::entry
        n_c5["ww: hostctl<br/>1 files, 13 symbols<br/>Core / utility"]:::default
        n_c3["ww: cli<br/>3 files, 43 symbols<br/>Core / utility"]:::entry
        n_c1["ww: __init__<br/>1 files, 0 symbols<br/>Core / utility"]:::default
    end
    subgraph lane_1["Tier 2 - foundation"]
        direction LR
        n_c4["core: ww_slot<br/>3 files, 31 symbols<br/>Core / utility"]:::default
        n_c2["core: ww_launch<br/>7 files, 102 symbols<br/>Core / utility"]:::default
    end
    n_c0 -->|"1"| n_c2
    n_c0 -->|"1"| n_c4
    n_c0 ~~~ n_c4
```

---

## Execution Flows

Entry points are scored from `__main__` guards, `main` functions, entry-style names and files, and call-graph sources. Each flow walks resolved calls in call-site order (depth <= 4, <= 40 steps); numbers give the call order, dashed arrows revisit an already expanded callee, red arrows are recursion. Interactive version with zoom and per-node docs: `readmenator-apidocs/index.html#/flows`.

### `ww_beacon.main`

`core/ww_beacon.c:660`, score 11: `main` in a compiled-language file; entry-style name `main`.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_core_ww_beacon_c__main["ww_beacon.main<br/>ww_beacon.c:660"]:::entry
    n_core_ww_beacon_c__now_ms["ww_beacon.now_ms<br/>ww_beacon.c:83"]:::default
    n_core_ww_beacon_c__usage["ww_beacon.usage<br/>ww_beacon.c:651"]:::default
    n_core_ww_beacon_c__c2_add["ww_beacon.c2_add<br/>ww_beacon.c:460"]:::default
    n_core_ww_crypto_h__ww_key_load["ww_crypto.ww_key_load<br/>ww_crypto.h:11"]:::external
    n_core_ww_crypto_h__ww_rat_key_resolve["ww_crypto.ww_rat_key_resolve<br/>ww_crypto.h:17"]:::external
    n_core_ww_beacon_c__c2_report["ww_beacon.c2_report<br/>ww_beacon.c:178"]:::default
    n_core_ww_beacon_c__local_ips["ww_beacon.local_ips<br/>ww_beacon.c:150"]:::default
    n_core_ww_crypto_h__ww_json_escape["ww_crypto.ww_json_escape<br/>ww_crypto.h:16"]:::external
    n_core_ww_beacon_c__xor_apply["ww_beacon.xor_apply<br/>ww_beacon.c:103"]:::default
    n_core_ww_crypto_h__ww_xor_apply["ww_crypto.ww_xor_apply<br/>ww_crypto.h:10"]:::external
    n_core_ww_crypto_h__ww_envelope_encrypt["ww_crypto.ww_envelope_encrypt<br/>ww_crypto.h:12"]:::external
    n_core_ww_http_h__ww_http_request["ww_http.ww_http_request<br/>ww_http.h:13"]:::external
    n_core_ww_beacon_c__c2_poll["ww_beacon.c2_poll<br/>ww_beacon.c:110"]:::default
    n_core_ww_crypto_h__ww_envelope_decrypt["ww_crypto.ww_envelope_decrypt<br/>ww_crypto.h:13"]:::external
    n_core_ww_beacon_c__dispatch["ww_beacon.dispatch<br/>ww_beacon.c:469"]:::default
    n_core_ww_crypto_h__ww_hex_decode["ww_crypto.ww_hex_decode<br/>ww_crypto.h:7"]:::external
    n_core_ww_beacon_c__out_printf["ww_beacon.out_printf<br/>ww_beacon.c:247"]:::default
    n_core_ww_beacon_c__op_execute["ww_beacon.op_execute<br/>ww_beacon.c:281"]:::default
    n_core_ww_beacon_c__compile_source["ww_beacon.compile_source<br/>ww_beacon.c:266"]:::default
    n_core_ww_pipeline_h__ww_pipeline_compile["ww_pipeline.ww_pipeline_compile<br/>ww_pipeline.h:18"]:::external
    n_core_ww_pipeline_h__ww_compile_free["ww_pipeline.ww_compile_free<br/>ww_pipeline.h:20"]:::external
    n_core_ww_slot_h__ww_slot_load["ww_slot.ww_slot_load<br/>ww_slot.h:19"]:::external
    n_core_ww_slot_h__ww_slot_call["ww_slot.ww_slot_call<br/>ww_slot.h:21"]:::external
    n_core_ww_slot_h__ww_slot_drop["ww_slot.ww_slot_drop<br/>ww_slot.h:23"]:::external
    n_core_ww_beacon_c__op_load["ww_beacon.op_load<br/>ww_beacon.c:309"]:::default
    n_core_ww_beacon_c__main -.->|"recursion"| n_core_ww_beacon_c__main
    n_core_ww_beacon_c__main -->|"1"| n_core_ww_beacon_c__now_ms
    n_core_ww_beacon_c__main -->|"2"| n_core_ww_beacon_c__usage
    n_core_ww_beacon_c__main -->|"3"| n_core_ww_beacon_c__c2_add
    n_core_ww_beacon_c__main -->|"4"| n_core_ww_crypto_h__ww_key_load
    n_core_ww_crypto_h__ww_key_load -.->|"recursion"| n_core_ww_crypto_h__ww_key_load
    n_core_ww_beacon_c__main -->|"5"| n_core_ww_crypto_h__ww_rat_key_resolve
    n_core_ww_crypto_h__ww_rat_key_resolve -.->|"recursion"| n_core_ww_crypto_h__ww_rat_key_resolve
    n_core_ww_beacon_c__main -->|"6"| n_core_ww_beacon_c__c2_report
    n_core_ww_beacon_c__c2_report -->|"1"| n_core_ww_beacon_c__local_ips
    n_core_ww_beacon_c__c2_report -->|"2"| n_core_ww_crypto_h__ww_json_escape
    n_core_ww_crypto_h__ww_json_escape -.->|"recursion"| n_core_ww_crypto_h__ww_json_escape
    n_core_ww_beacon_c__c2_report -->|"3"| n_core_ww_beacon_c__xor_apply
    n_core_ww_beacon_c__xor_apply -->|"1"| n_core_ww_crypto_h__ww_xor_apply
    n_core_ww_crypto_h__ww_xor_apply -.->|"recursion"| n_core_ww_crypto_h__ww_xor_apply
    n_core_ww_beacon_c__c2_report -->|"4"| n_core_ww_crypto_h__ww_envelope_encrypt
    n_core_ww_crypto_h__ww_envelope_encrypt -.->|"recursion"| n_core_ww_crypto_h__ww_envelope_encrypt
    n_core_ww_beacon_c__c2_report -->|"5"| n_core_ww_http_h__ww_http_request
    n_core_ww_http_h__ww_http_request -.->|"recursion"| n_core_ww_http_h__ww_http_request
    n_core_ww_beacon_c__main -->|"7"| n_core_ww_beacon_c__c2_poll
    n_core_ww_beacon_c__c2_poll -.-> n_core_ww_http_h__ww_http_request
    n_core_ww_beacon_c__c2_poll -->|"1"| n_core_ww_crypto_h__ww_envelope_decrypt
    n_core_ww_crypto_h__ww_envelope_decrypt -.->|"recursion"| n_core_ww_crypto_h__ww_envelope_decrypt
    n_core_ww_beacon_c__c2_poll -.-> n_core_ww_beacon_c__xor_apply
    n_core_ww_beacon_c__main -->|"8"| n_core_ww_beacon_c__dispatch
    n_core_ww_beacon_c__dispatch -->|"1"| n_core_ww_crypto_h__ww_hex_decode
    n_core_ww_crypto_h__ww_hex_decode -.->|"recursion"| n_core_ww_crypto_h__ww_hex_decode
    n_core_ww_beacon_c__dispatch -->|"2"| n_core_ww_beacon_c__out_printf
    n_core_ww_beacon_c__dispatch -->|"3"| n_core_ww_beacon_c__op_execute
    n_core_ww_beacon_c__op_execute -->|"1"| n_core_ww_beacon_c__compile_source
    n_core_ww_beacon_c__compile_source -->|"1"| n_core_ww_pipeline_h__ww_pipeline_compile
    n_core_ww_beacon_c__compile_source -->|"2"| n_core_ww_pipeline_h__ww_compile_free
    n_core_ww_beacon_c__op_execute -.-> n_core_ww_beacon_c__out_printf
    n_core_ww_beacon_c__op_execute -->|"2"| n_core_ww_slot_h__ww_slot_load
    n_core_ww_slot_h__ww_slot_load -.->|"recursion"| n_core_ww_slot_h__ww_slot_load
    n_core_ww_beacon_c__op_execute -->|"3"| n_core_ww_slot_h__ww_slot_call
    n_core_ww_slot_h__ww_slot_call -.->|"recursion"| n_core_ww_slot_h__ww_slot_call
    n_core_ww_beacon_c__op_execute -->|"4"| n_core_ww_slot_h__ww_slot_drop
    n_core_ww_slot_h__ww_slot_drop -.->|"recursion"| n_core_ww_slot_h__ww_slot_drop
    n_core_ww_beacon_c__dispatch -->|"4"| n_core_ww_beacon_c__op_load
    linkStyle 0,5,7,11,14,16,18,22,26,34,36,38 stroke:#f87171,stroke-width:2px;
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_core_ww_beacon_c as ww_beacon.c
    participant p_core_ww_crypto_h as ww_crypto.h
    participant p_core_ww_http_h as ww_http.h
    participant p_core_ww_pipeline_h as ww_pipeline.h
    participant p_core_ww_slot_h as ww_slot.h
    p_core_ww_beacon_c->>p_core_ww_crypto_h: ww_key_load()
    p_core_ww_beacon_c->>p_core_ww_crypto_h: ww_rat_key_resolve()
    p_core_ww_beacon_c->>p_core_ww_crypto_h: ww_json_escape()
    p_core_ww_beacon_c->>p_core_ww_crypto_h: ww_xor_apply()
    p_core_ww_beacon_c->>p_core_ww_crypto_h: ww_envelope_encrypt()
    p_core_ww_beacon_c->>p_core_ww_http_h: ww_http_request()
    p_core_ww_beacon_c->>p_core_ww_crypto_h: ww_envelope_decrypt()
    p_core_ww_beacon_c->>p_core_ww_crypto_h: ww_hex_decode()
    p_core_ww_beacon_c->>p_core_ww_pipeline_h: ww_pipeline_compile()
    p_core_ww_beacon_c->>p_core_ww_pipeline_h: ww_compile_free()
    p_core_ww_beacon_c->>p_core_ww_slot_h: ww_slot_load()
    p_core_ww_beacon_c->>p_core_ww_slot_h: ww_slot_call()
    p_core_ww_beacon_c->>p_core_ww_slot_h: ww_slot_drop()
```

### `ww_host.main`

`core/ww_host.c:124`, score 11: `main` in a compiled-language file; entry-style name `main`.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_core_ww_host_c__main["ww_host.main<br/>ww_host.c:124"]:::entry
    n_core_ww_host_c__cmd_load["ww_host.cmd_load<br/>ww_host.c:50"]:::default
    n_core_ww_host_c__hex_decode["ww_host.hex_decode<br/>ww_host.c:29"]:::default
    n_core_ww_host_c__hexval["ww_host.hexval<br/>ww_host.c:18"]:::default
    n_core_ww_slot_h__ww_slot_load["ww_slot.ww_slot_load<br/>ww_slot.h:19"]:::external
    n_core_ww_slot_h__ww_slot_find["ww_slot.ww_slot_find<br/>ww_slot.h:18"]:::external
    n_core_ww_host_c__cmd_call["ww_host.cmd_call<br/>ww_host.c:85"]:::default
    n_core_ww_slot_h__ww_slot_call["ww_slot.ww_slot_call<br/>ww_slot.h:21"]:::external
    n_core_ww_slot_h__ww_slot_list["ww_slot.ww_slot_list<br/>ww_slot.h:25"]:::external
    n_core_ww_slot_h__ww_slot_drop["ww_slot.ww_slot_drop<br/>ww_slot.h:23"]:::external
    n_core_ww_host_c__cmd_jit["ww_host.cmd_jit<br/>ww_host.c:107"]:::default
    n_core_ww_slot_h__ww_slot_destroy_all["ww_slot.ww_slot_destroy_all<br/>ww_slot.h:24"]:::external
    n_core_ww_host_c__main -.->|"recursion"| n_core_ww_host_c__main
    n_core_ww_host_c__main -->|"1"| n_core_ww_host_c__cmd_load
    n_core_ww_host_c__cmd_load -->|"1"| n_core_ww_host_c__hex_decode
    n_core_ww_host_c__hex_decode -->|"1"| n_core_ww_host_c__hexval
    n_core_ww_host_c__cmd_load -->|"2"| n_core_ww_slot_h__ww_slot_load
    n_core_ww_slot_h__ww_slot_load -.->|"recursion"| n_core_ww_slot_h__ww_slot_load
    n_core_ww_host_c__cmd_load -->|"3"| n_core_ww_slot_h__ww_slot_find
    n_core_ww_slot_h__ww_slot_find -.->|"recursion"| n_core_ww_slot_h__ww_slot_find
    n_core_ww_host_c__main -->|"2"| n_core_ww_host_c__cmd_call
    n_core_ww_host_c__cmd_call -->|"1"| n_core_ww_slot_h__ww_slot_call
    n_core_ww_slot_h__ww_slot_call -.->|"recursion"| n_core_ww_slot_h__ww_slot_call
    n_core_ww_host_c__main -->|"3"| n_core_ww_slot_h__ww_slot_list
    n_core_ww_slot_h__ww_slot_list -.->|"recursion"| n_core_ww_slot_h__ww_slot_list
    n_core_ww_host_c__main -->|"4"| n_core_ww_slot_h__ww_slot_drop
    n_core_ww_slot_h__ww_slot_drop -.->|"recursion"| n_core_ww_slot_h__ww_slot_drop
    n_core_ww_host_c__main -->|"5"| n_core_ww_host_c__cmd_jit
    n_core_ww_host_c__cmd_jit -.-> n_core_ww_slot_h__ww_slot_find
    n_core_ww_host_c__main -->|"6"| n_core_ww_slot_h__ww_slot_destroy_all
    n_core_ww_slot_h__ww_slot_destroy_all -.->|"recursion"| n_core_ww_slot_h__ww_slot_destroy_all
    linkStyle 0,5,7,10,12,14,18 stroke:#f87171,stroke-width:2px;
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_core_ww_host_c as ww_host.c
    participant p_core_ww_slot_h as ww_slot.h
    p_core_ww_host_c->>p_core_ww_slot_h: ww_slot_load()
    p_core_ww_host_c->>p_core_ww_slot_h: ww_slot_find()
    p_core_ww_host_c->>p_core_ww_slot_h: ww_slot_call()
    p_core_ww_host_c->>p_core_ww_slot_h: ww_slot_list()
    p_core_ww_host_c->>p_core_ww_slot_h: ww_slot_drop()
    p_core_ww_host_c->>p_core_ww_slot_h: ww_slot_destroy_all()
```

### `ww_launch.main`

`core/ww_launch.c:891`, score 11: `main` in a compiled-language file; entry-style name `main`.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_core_ww_launch_c__main["ww_launch.main<br/>ww_launch.c:891"]:::entry
    n_core_ww_launch_c__usage["ww_launch.usage<br/>ww_launch.c:878"]:::default
    n_core_ww_launch_c__canary_contract_ok["ww_launch.canary_contract_ok<br/>ww_launch.c:268"]:::default
    n_core_ww_launch_c__canary_seg["ww_launch.canary_seg<br/>ww_launch.c:260"]:::default
    n_core_ww_launch_c__die["ww_launch.die<br/>ww_launch.c:143"]:::default
    n_core_ww_launch_c__load_key["ww_launch.load_key<br/>ww_launch.c:216"]:::default
    n_core_ww_launch_c__read_file["ww_launch.read_file<br/>ww_launch.c:205"]:::default
    n_core_ww_launch_c__read_fd_all["ww_launch.read_fd_all<br/>ww_launch.c:172"]:::default
    n_core_ww_launch_c__env_or["ww_launch.env_or<br/>ww_launch.c:871"]:::default
    n_core_ww_launch_c__run_bof["ww_launch.run_bof<br/>ww_launch.c:640"]:::default
    n_core_ww_launch_c__find_canary["ww_launch.find_canary<br/>ww_launch.c:283"]:::default
    n_core_ww_launch_c__ev["ww_launch.ev<br/>ww_launch.c:82"]:::default
    n_core_ww_launch_c__now_ns["ww_launch.now_ns<br/>ww_launch.c:75"]:::default
    n_core_ww_launch_c__jesc["ww_launch.jesc<br/>ww_launch.c:96"]:::default
    n_core_ww_loader_h__ww_bof_load_file["ww_loader.ww_bof_load_file<br/>ww_loader.h:18"]:::external
    n_ww_validate_py__failed["validate.Report.failed<br/>validate.py:65"]:::external
    n_core_ww_loader_h__ww_bof_release["ww_loader.ww_bof_release<br/>ww_loader.h:16"]:::external
    n_core_ww_loader_h__ww_bof_invoke["ww_loader.ww_bof_invoke<br/>ww_loader.h:19"]:::external
    n_core_ww_launch_c__sample_child["ww_launch.sample_child<br/>ww_launch.c:540"]:::default
    n_core_ww_launch_c__proc_alive["ww_launch.proc_alive<br/>ww_launch.c:519"]:::default
    n_core_ww_launch_c__backed_kind["ww_launch.backed_kind<br/>ww_launch.c:343"]:::default
    n_core_ww_launch_c__seen_region["ww_launch.seen_region<br/>ww_launch.c:360"]:::default
    n_core_ww_launch_c__scan_region["ww_launch.scan_region<br/>ww_launch.c:457"]:::default
    n_core_ww_launch_c__scan_should["ww_launch.scan_should<br/>ww_launch.c:392"]:::default
    n_core_ww_launch_c__memmem_find["ww_launch.memmem_find<br/>ww_launch.c:424"]:::default
    n_core_ww_launch_c__seen_magic["ww_launch.seen_magic<br/>ww_launch.c:378"]:::default
    n_core_ww_launch_c__dump_mem["ww_launch.dump_mem<br/>ww_launch.c:435"]:::default
    n_core_ww_launch_c__main -.->|"recursion"| n_core_ww_launch_c__main
    n_core_ww_launch_c__main -->|"1"| n_core_ww_launch_c__usage
    n_core_ww_launch_c__main -->|"2"| n_core_ww_launch_c__canary_contract_ok
    n_core_ww_launch_c__canary_contract_ok -->|"1"| n_core_ww_launch_c__canary_seg
    n_core_ww_launch_c__main -->|"3"| n_core_ww_launch_c__die
    n_core_ww_launch_c__main -->|"4"| n_core_ww_launch_c__load_key
    n_core_ww_launch_c__load_key -->|"1"| n_core_ww_launch_c__read_file
    n_core_ww_launch_c__read_file -.-> n_core_ww_launch_c__die
    n_core_ww_launch_c__read_file -->|"1"| n_core_ww_launch_c__read_fd_all
    n_core_ww_launch_c__read_fd_all -.-> n_core_ww_launch_c__die
    n_core_ww_launch_c__main -->|"5"| n_core_ww_launch_c__env_or
    n_core_ww_launch_c__main -->|"6"| n_core_ww_launch_c__run_bof
    n_core_ww_launch_c__run_bof -.-> n_core_ww_launch_c__read_file
    n_core_ww_launch_c__run_bof -->|"1"| n_core_ww_launch_c__find_canary
    n_core_ww_launch_c__find_canary -.-> n_core_ww_launch_c__canary_contract_ok
    n_core_ww_launch_c__find_canary -->|"1"| n_core_ww_launch_c__ev
    n_core_ww_launch_c__ev -->|"1"| n_core_ww_launch_c__now_ns
    n_core_ww_launch_c__find_canary -->|"2"| n_core_ww_launch_c__jesc
    n_core_ww_launch_c__run_bof -.-> n_core_ww_launch_c__ev
    n_core_ww_launch_c__run_bof -.-> n_core_ww_launch_c__jesc
    n_core_ww_launch_c__run_bof -.-> n_core_ww_launch_c__die
    n_core_ww_launch_c__run_bof -->|"2"| n_core_ww_loader_h__ww_bof_load_file
    n_core_ww_loader_h__ww_bof_load_file -.->|"recursion"| n_core_ww_loader_h__ww_bof_load_file
    n_core_ww_launch_c__run_bof -->|"3"| n_ww_validate_py__failed
    n_core_ww_launch_c__run_bof -->|"4"| n_core_ww_loader_h__ww_bof_release
    n_core_ww_loader_h__ww_bof_release -.->|"recursion"| n_core_ww_loader_h__ww_bof_release
    n_core_ww_launch_c__run_bof -->|"5"| n_core_ww_loader_h__ww_bof_invoke
    n_core_ww_loader_h__ww_bof_invoke -.->|"recursion"| n_core_ww_loader_h__ww_bof_invoke
    n_core_ww_launch_c__run_bof -->|"6"| n_core_ww_launch_c__sample_child
    n_core_ww_launch_c__sample_child -->|"1"| n_core_ww_launch_c__proc_alive
    n_core_ww_launch_c__sample_child -.-> n_core_ww_launch_c__ev
    n_core_ww_launch_c__sample_child -->|"2"| n_core_ww_launch_c__backed_kind
    n_core_ww_launch_c__sample_child -->|"3"| n_core_ww_launch_c__seen_region
    n_core_ww_launch_c__sample_child -.-> n_core_ww_launch_c__jesc
    n_core_ww_launch_c__sample_child -->|"4"| n_core_ww_launch_c__scan_region
    n_core_ww_launch_c__scan_region -->|"1"| n_core_ww_launch_c__scan_should
    n_core_ww_launch_c__scan_region -->|"2"| n_core_ww_launch_c__memmem_find
    n_core_ww_launch_c__scan_region -->|"3"| n_core_ww_launch_c__seen_magic
    n_core_ww_launch_c__scan_region -.-> n_core_ww_launch_c__ev
    n_core_ww_launch_c__scan_region -->|"4"| n_core_ww_launch_c__dump_mem
    linkStyle 0,22,25,27 stroke:#f87171,stroke-width:2px;
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_core_ww_launch_c as ww_launch.c
    participant p_core_ww_loader_h as ww_loader.h
    participant p_ww_validate_py as validate.py
    p_core_ww_launch_c->>p_core_ww_loader_h: ww_bof_load_file()
    p_core_ww_launch_c->>p_ww_validate_py: Report.failed()
    p_core_ww_launch_c->>p_core_ww_loader_h: ww_bof_release()
    p_core_ww_launch_c->>p_core_ww_loader_h: ww_bof_invoke()
```

---

## Ranked Context

Files ranked by composite score for the current query context. The ranking combines Personalized PageRank (query relevance), global authority, test coverage, documentation coverage, and code freshness. Model: v1.0.

| Rank | File | Composite | PPR | Authority | Test | Doc |
|------|------|-----------|-----|-----------|------|-----|
| 1 | `deploy.sh` | 0.2000 | 0.0000 | 0.0000 | 0.00 | 2.00 |
| 2 | `__init__.py` | 0.1371 | 0.1475 | 0.1475 | 0.00 | 1.00 |
| 3 | `canary.py` | 0.1333 | 0.0000 | 0.0000 | 0.00 | 1.33 |
| 4 | `app.py` | 0.1000 | 0.0000 | 0.0000 | 0.00 | 1.00 |
| 5 | `driver.py` | 0.1000 | 0.0000 | 0.0000 | 0.00 | 1.00 |
| 6 | `driver.py` | 0.1000 | 0.0000 | 0.0000 | 0.00 | 1.00 |
| 7 | `lazyc2_link.py` | 0.0714 | 0.0549 | 0.0549 | 0.00 | 0.36 |
| 8 | `manifest.py` | 0.0667 | 0.0000 | 0.0000 | 0.00 | 0.67 |
| 9 | `spec_check.py` | 0.0617 | 0.0179 | 0.0179 | 0.00 | 0.50 |
| 10 | `runner.py` | 0.0452 | 0.0256 | 0.0256 | 0.00 | 0.29 |

---

## God Nodes

Most architecturally central files ranked by combined import/export degree and symbol richness.

| File | Score | Connections | PageRank |
|------|-------|-------------|----------|
| `__init__.py` | 18.0 | | 0.1475 |
| `ww_beacon.c` | 14.7 | | 0.0000 |
| `ww_launch.c` | 10.8 | | 0.0000 |
| `ww_crypto.h` | 9.1 | | 0.0000 |
| `ww_io.h` | 8.5 | | 0.0000 |
| `ww_loader.h` | 6.9 | | 0.0000 |
| `ww_slot.h` | 6.9 | | 0.0000 |
| `ww_lzss.h` | 6.4 | | 0.0000 |
| `ww_crypto.c` | 5.4 | | 0.0000 |
| `lazyc2_link.py` | 5.4 | | 0.0549 |

---

## Community Analysis

Files grouped by import-based community detection. Cohesion measures how tightly connected each community is internally.

### core: ww_beacon (Cohesion: 0.86)

**10 files** in this community:

- `ww_beacon.c` (c, 27 symbols)
- `ww_crypto.c` (c, 14 symbols)
- `ww_crypto.h` (h, 11 symbols)
- `ww_http.c` (c, 7 symbols)
- `ww_http.h` (h, 3 symbols)
- `ww_io.c` (c, 5 symbols)
- `ww_io.h` (h, 5 symbols)
- `ww_pipeline.c` (c, 6 symbols)
- `ww_pipeline.h` (h, 4 symbols)
- `ww_mock_c2.c` (c, 6 symbols)

### ww: __init__ (Cohesion: 0.89)

**9 files** in this community:

- `bdd.py` (py, 21 symbols)
- `test_collector.py` (py, 4 symbols)
- `test_lazyc2_link.py` (py, 9 symbols)
- `test_manifest.py` (py, 7 symbols)
- `test_report.py` (py, 3 symbols)
- `test_runner.py` (py, 4 symbols)
- `test_tasking.py` (py, 10 symbols)
- `test_validate.py` (py, 6 symbols)
- `__init__.py` (py, 0 symbols)

### core: ww_launch (Cohesion: 0.88)

**7 files** in this community:

- `ww_launch.c` (c, 48 symbols)
- `ww_loader.c` (c, 18 symbols)
- `ww_loader.h` (h, 9 symbols)
- `ww_lzss.c` (c, 13 symbols)
- `ww_lzss.h` (h, 4 symbols)
- `ww_tasking.c` (c, 4 symbols)
- `ww_tasking.h` (h, 6 symbols)

### ww: cli (Cohesion: 0.75)

**4 files** in this community:

- `spec_check.py` (py, 2 symbols)
- `cli.py` (py, 15 symbols)
- `lazyc2_link.py` (py, 14 symbols)
- `runner.py` (py, 14 symbols)

### core: ww_slot (Cohesion: 0.67)

**3 files** in this community:

- `ww_host.c` (c, 7 symbols)
- `ww_slot.c` (c, 15 symbols)
- `ww_slot.h` (h, 9 symbols)

### ww: hostctl (Cohesion: 1.00)

**2 files** in this community:

- `test_host.py` (py, 2 symbols)
- `hostctl.py` (py, 13 symbols)

---

## Surprising Connections

Files in different communities connected through 3+ indirect hops.

- `ww_crypto.c` <-> `ww_lzss.c` (6 hops, across 2 communities)
- `ww_crypto.c` <-> `ww_tasking.c` (6 hops, across 2 communities)
- `ww_host.c` <-> `ww_lzss.c` (6 hops, across 3 communities)
- `ww_host.c` <-> `ww_tasking.c` (6 hops, across 3 communities)
- `ww_http.c` <-> `ww_lzss.c` (6 hops, across 2 communities)

---

## Suggested Questions

Auto-generated exploration prompts based on graph structure:

- What does __init__.py depend on, and what depends on it? (9 connections)
- What does ww_beacon.c depend on, and what depends on it? (6 connections)
- What does ww_launch.c depend on, and what depends on it? (3 connections)
- How are the 10 files in 'core: ww_beacon' related to each other?
- Why are ww_crypto.c and ww_lzss.c connected through 6 hops across 2 communities?

---

## Force-Graph Explorer

Heterogeneous explorer payload (files, communities, layers, externals) rendered with force-graph physics, stable family colors, log2 node sizing, and convex-hull community overlays. Open `readmenator-maps/graph-force.html` (linked from the maps gallery) or run `explorer`.

- Nodes: 148 (community: 6, external: 76, file: 61, layer: 5)
- Edges: 452

---

## Corpus Analytics

Attribution funnel and distributions for the explorer dashboard.

- Files: 61 | With symbols: 54 | Attributed: 35 | God nodes: 10 | Symbols: 474

- Layer `utility`: 36 files
- Layer `testing`: 18 files
- Layer `presentation`: 4 files
- Layer `infrastructure`: 2 files
- Layer `business_logic`: 1 files

- Language `py`: 32 files
- Language `c`: 16 files
- Language `h`: 8 files
- Language `sh`: 4 files
- Language `S`: 1 files

---

## Taint Propagation Map

Taint analysis traces how dangerous imports propagate through the codebase via transitive dependencies. Source files import dangerous modules directly; sink files receive the danger indirectly.

**Taint Sources:** 15 | **Taint Sinks:** 16 | **Propagation Paths:** 20

- `driver.py` imports `subprocess` (0 hop to `driver.py`) [high]
  Path: driver.py
- `bdd.py` imports `subprocess` (0 hop to `bdd.py`) [high]
  Path: bdd.py
- `bdd.py` imports `subprocess` (1 hop to `__init__.py`) [high]
  Path: bdd.py -> __init__.py
- `mutation.py` imports `subprocess` (0 hop to `mutation.py`) [high]
  Path: mutation.py
- `t_ww.py` imports `subprocess` (0 hop to `t_ww.py`) [high]
  Path: t_ww.py
- `test_c_beacon.py` imports `subprocess` (0 hop to `test_c_beacon.py`) [high]
  Path: test_c_beacon.py
- `test_canary.py` imports `subprocess` (0 hop to `test_canary.py`) [high]
  Path: test_canary.py
- `test_native_beacon.py` imports `subprocess` (0 hop to `test_native_beacon.py`) [high]
  Path: test_native_beacon.py
- `test_rules.py` imports `compile` (0 hop to `test_rules.py`) [medium]
  Path: test_rules.py
- `test_tasking.py` imports `subprocess` (0 hop to `test_tasking.py`) [high]
  Path: test_tasking.py
- `test_tasking.py` imports `subprocess` (1 hop to `__init__.py`) [high]
  Path: test_tasking.py -> __init__.py
- `cli.py` imports `subprocess` (0 hop to `cli.py`) [high]
  Path: cli.py
- `cli.py` imports `subprocess` (1 hop to `lazyc2_link.py`) [high]
  Path: cli.py -> lazyc2_link.py
- `collector.py` imports `subprocess` (0 hop to `collector.py`) [high]
  Path: collector.py
- `hostctl.py` imports `subprocess` (0 hop to `hostctl.py`) [high]
  Path: hostctl.py
- `lazyc2_link.py` imports `urllib.request` (0 hop to `lazyc2_link.py`) [medium]
  Path: lazyc2_link.py
- `lazyc2_link.py` imports `subprocess` (0 hop to `lazyc2_link.py`) [high]
  Path: lazyc2_link.py
- `manifest.py` imports `subprocess` (0 hop to `manifest.py`) [high]
  Path: manifest.py
- `runner.py` imports `subprocess` (0 hop to `runner.py`) [high]
  Path: runner.py
- `runner.py` imports `subprocess` (1 hop to `lazyc2_link.py`) [high]
  Path: runner.py -> lazyc2_link.py

---

## Hotspot Analysis

Files ranked by combined complexity (symbol count) and centrality (connection count). High-scoring files are architecturally critical and may need refactoring attention.

| File | Complexity | Centrality | Combined | Symbols | Connections |
|------|-----------|------------|----------|---------|-------------|
| `deploy.sh` | 0.021 | 0.000 | 0.008 | 1 | 0 |
| `__init__.py` | 0.000 | 0.321 | 0.193 | 0 | 9 |
| `canary.py` | 0.062 | 0.107 | 0.089 | 3 | 3 |
| `app.py` | 0.000 | 0.000 | 0.000 | 0 | 0 |
| `driver.py` | 0.000 | 0.214 | 0.129 | 0 | 6 |
| `driver.py` | 0.000 | 0.143 | 0.086 | 0 | 4 |
| `lazyc2_link.py` | 0.292 | 0.857 | 0.631 | 14 | 24 |
| `manifest.py` | 0.250 | 0.321 | 0.293 | 12 | 9 |
| `spec_check.py` | 0.042 | 0.357 | 0.231 | 2 | 10 |
| `runner.py` | 0.292 | 0.714 | 0.545 | 14 | 20 |
| `ww_launch.c` | 1.000 | 0.821 | 0.893 | 48 | 23 |
| `ww_beacon.c` | 0.562 | 1.000 | 0.825 | 27 | 28 |
| `ww_loader.c` | 0.375 | 0.500 | 0.450 | 18 | 14 |
| `cli.py` | 0.312 | 0.500 | 0.425 | 15 | 14 |
| `bdd.py` | 0.438 | 0.393 | 0.411 | 21 | 11 |

---

## Dataflow Analysis

Procedural intra-function dataflow findings (zero tokens, regex-based heuristics, all INFERRED). Each lead is grounded at file:line for manual review.

**10 findings** (DEAD_STORE: 2, UNCHECKED_ALLOC: 8).

| File | Function | Line | Kind | Variable | Description |
|------|----------|------|------|----------|-------------|
| `core/ww_launch.c` | `run_bof` | 651 | `UNCHECKED_ALLOC` | `tmp` | Result of allocator stored in `tmp` is never checked against NULL. |
| `core/ww_loader.c` | `ww_elf_load` | 537 | `DEAD_STORE` | `w` | `w` assigned at line 537 but never read afterwards. |
| `core/ww_loader.c` | `ww_elf_load` | 432 | `UNCHECKED_ALLOC` | `base` | Result of allocator stored in `base` is never checked against NULL. |
| `core/ww_pipeline.c` | `run_ld` | 60 | `DEAD_STORE` | `k` | `k` assigned at line 60 but never read afterwards. |
| `scenarios/S09_frosty_bridge/component.py` | `main` | 51 | `UNCHECKED_ALLOC` | `log` | Result of allocator stored in `log` is never checked against NULL. |
| `scenarios/S09_frosty_bridge/component.py` | `note` | 70 | `UNCHECKED_ALLOC` | `srv` | Result of allocator stored in `srv` is never checked against NULL. |
| `scenarios/S09_frosty_bridge/component.py` | `note` | 99 | `UNCHECKED_ALLOC` | `conn` | Result of allocator stored in `conn` is never checked against NULL. |
| `tests/test_c_beacon.py` | `setUp` | 21 | `UNCHECKED_ALLOC` | `s` | Result of allocator stored in `s` is never checked against NULL. |
| `tools/ww_mock_c2.c` | `main` | 132 | `UNCHECKED_ALLOC` | `srv` | Result of allocator stored in `srv` is never checked against NULL. |
| `tools/ww_mock_c2.c` | `main` | 171 | `UNCHECKED_ALLOC` | `b64` | Result of allocator stored in `b64` is never checked against NULL. |

---

## Concept Graph

Semantic second-brain layer: nouns are concept nodes, verbs are edges. Each noun maps atomically to a file set (EXTRACTED); each verb aggregates structural imports, calls, and inherits into consumes, invokes, extends, depends_on, or bridges (INFERRED).

**50 concepts, 100 relations.**

| Concept | Files | Mentions |
|---------|-------|----------|
| `run` | 15 | 27 |
| `load` | 14 | 23 |
| `source` | 12 | 14 |
| `key` | 11 | 22 |
| `pack` | 10 | 17 |
| `gnu` | 10 | 10 |
| `report` | 9 | 16 |
| `payload` | 8 | 15 |
| `all` | 8 | 12 |
| `read` | 8 | 12 |
| `file` | 7 | 10 |
| `scenarios` | 7 | 7 |
| `canary` | 6 | 22 |
| `tasking` | 6 | 20 |
| `compile` | 6 | 10 |
| `profile` | 6 | 9 |
| `decode` | 6 | 8 |
| `one` | 6 | 7 |
| `when` | 6 | 7 |
| `write` | 6 | 7 |
| `validate` | 5 | 17 |
| `bof` | 5 | 15 |
| `check` | 5 | 8 |
| `contract` | 5 | 8 |
| `build` | 5 | 7 |
| `hex` | 5 | 7 |
| `json` | 5 | 7 |
| `magic` | 5 | 6 |
| `unpack` | 5 | 6 |
| `encode` | 5 | 5 |

### Verb Edges

| Source | Verb | Target | Strength | Evidence |
|--------|------|--------|----------|----------|
| `gnu` | `depends_on` | `load` | 1.00 | 10 |
| `source` | `depends_on` | `load` | 1.00 | 10 |
| `gnu` | `depends_on` | `all` | 0.70 | 7 |
| `gnu` | `depends_on` | `file` | 0.70 | 7 |
| `source` | `depends_on` | `all` | 0.70 | 7 |
| `source` | `depends_on` | `file` | 0.70 | 7 |
| `bof` | `depends_on` | `load` | 0.50 | 5 |
| `gnu` | `depends_on` | `decode` | 0.50 | 5 |
| `gnu` | `depends_on` | `encode` | 0.50 | 5 |
| `key` | `depends_on` | `load` | 0.50 | 5 |
| `load` | `depends_on` | `all` | 0.50 | 5 |
| `load` | `depends_on` | `file` | 0.50 | 5 |
| `max` | `depends_on` | `load` | 0.50 | 5 |
| `source` | `depends_on` | `decode` | 0.50 | 5 |
| `source` | `depends_on` | `encode` | 0.50 | 5 |
| `bof` | `depends_on` | `file` | 0.40 | 4 |
| `compile` | `depends_on` | `load` | 0.40 | 4 |
| `elf` | `depends_on` | `load` | 0.40 | 4 |
| `gnu` | `depends_on` | `decrypt` | 0.40 | 4 |
| `gnu` | `depends_on` | `envelope` | 0.40 | 4 |
| `gnu` | `depends_on` | `hex` | 0.40 | 4 |
| `gnu` | `depends_on` | `json` | 0.40 | 4 |
| `gnu` | `depends_on` | `key` | 0.40 | 4 |
| `gnu` | `depends_on` | `memfd` | 0.40 | 4 |
| `gnu` | `depends_on` | `rat` | 0.40 | 4 |
| `gnu` | `depends_on` | `read` | 0.40 | 4 |
| `gnu` | `depends_on` | `resolve` | 0.40 | 4 |
| `gnu` | `depends_on` | `write` | 0.40 | 4 |
| `key` | `depends_on` | `decrypt` | 0.40 | 4 |
| `key` | `depends_on` | `envelope` | 0.40 | 4 |

### Dialectic Prompts

- Thesis: `aes` centralizes 4 files; Antithesis: `decrypt` pulls 4 files with 3 shared (Jaccard 0.60); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `envelope` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `lzss` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `rat` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `aes` centralizes 4 files; Antithesis: `resolve` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `all` centralizes 8 files; Antithesis: `file` pulls 7 files with 4 shared (Jaccard 0.36); Synthesis: should they merge, split by layer, or keep `depends_on` explicit?
- Thesis: `all` centralizes 8 files; Antithesis: `find` pulls 4 files with 3 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `all` centralizes 8 files; Antithesis: `memfd` pulls 5 files with 3 shared (Jaccard 0.30); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `all` centralizes 8 files; Antithesis: `read` pulls 8 files with 4 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?
- Thesis: `beacon` centralizes 4 files; Antithesis: `lazyc2` pulls 4 files with 2 shared (Jaccard 0.33); Synthesis: should they merge, split by layer, or keep `bridges` explicit?

---

## Change Impact Analysis

Files sorted by how many other files would be affected if they changed. High-impact files should be changed with caution.

| File | Direct Dependents | Transitive Dependents | Total Impact |
|------|------------------|----------------------|--------------|
| `__init__.py` | 9 | 0 | 9 |
| `ww_crypto.h` | 4 | 0 | 4 |
| `ww_io.h` | 4 | 0 | 4 |
| `ww_loader.h` | 3 | 0 | 3 |
| `ww_lzss.h` | 3 | 0 | 3 |
| `ww_slot.h` | 3 | 0 | 3 |
| `lazyc2_link.py` | 2 | 1 | 3 |
| `ww_http.h` | 2 | 0 | 2 |
| `ww_pipeline.h` | 2 | 0 | 2 |
| `ww_tasking.h` | 2 | 0 | 2 |
| `hostctl.py` | 1 | 0 | 1 |
| `runner.py` | 1 | 0 | 1 |
| `app.py` | 0 | 0 | 0 |
| `ww_beacon.c` | 0 | 0 | 0 |
| `ww_crypto.c` | 0 | 0 | 0 |

---

## Suggested Linting Rules

Automatically suggested linting and security rules based on patterns detected in the codebase. These can be exported as Semgrep rules using the `--export-rules` flag.

| Rule ID | Severity | Description | Language | Matches |
|---------|----------|-------------|----------|---------|
| `RM001` | info | Large number of functions in py: 221 total | py | 221 |
| `RM002` | info | Large number of functions in c: 135 total | c | 135 |
| `RM003` | info | Large number of functions in h: 35 total | h | 35 |
| `RM004` | info | Print statement found (consider logging instead) | python | 34 |

---

## Orphans

Files with no documentation or low connectivity. These are candidates for documentation investment or cleanup.

- `ww_beacon.c` (27 symbols, no doc)
- `ww_crypto.c` (14 symbols, no doc)
- `ww_crypto.h` (11 symbols, no doc)
- `ww_host.c` (7 symbols, no doc)
- `ww_http.c` (7 symbols, no doc)
- `ww_http.h` (3 symbols, no doc)
- `ww_io.c` (5 symbols, no doc)
- `ww_io.h` (5 symbols, no doc)
- `ww_jump.S` (1 symbols, no doc)
- `ww_loader.c` (18 symbols, no doc)
- `ww_loader.h` (9 symbols, no doc)
- `ww_lzss.c` (13 symbols, no doc)
- `ww_lzss.h` (4 symbols, no doc)
- `ww_pipeline.c` (6 symbols, no doc)
- `ww_pipeline.h` (4 symbols, no doc)
- `ww_slot.c` (15 symbols, no doc)
- `ww_slot.h` (9 symbols, no doc)
- `ww_tasking.c` (4 symbols, no doc)
- `ww_tasking.h` (6 symbols, no doc)
- `install.sh` (0 symbols, no doc)
- *... and 18 more*

---

## Query Recipes

Example queries you can run against this knowledge base using the ranking engine:

```
# Find files most relevant to a concept
readmenator query "Where is the import resolver implemented?"

# Rank files by relevance to a topic
readmenator query "How does documentation generation work?"

# Explain why a file ranks highly
readmenator query "explain readmenator/_documentation.py"

# Trace dependency paths with ranked context
readmenator query "path from CLI to exporter"
```

The ranking model uses the following signals:

- **Personalized PageRank** (45% weight): query-specific relevance via seed propagation
- **Global Authority** (20% weight): structural importance via standard PageRank
- **Test Coverage** (15% weight): fraction of symbols referenced in test files
- **Doc Coverage** (10% weight): presence of docstrings and file-level docs
- **Freshness** (10% weight): recent modification activity

Results include score decomposition and justification paths for each ranked item.

---

## Structural Knowledge Map

> **Note:** The visual graph below has been intelligently pruned to the top 300 most relevant nodes to prevent rendering crashes. Full details of all files are documented in the Architecture Reference.

```mermaid
graph LR
    classDef mod fill:#1e1e1e,stroke:#ff6666,stroke-width:2px,color:#fff;
    classDef cls fill:#2d2d2d,stroke:#4ec9b0,stroke-width:2px,color:#fff;
    classDef fn fill:#333,stroke:#dcdcaa,stroke-width:1px,color:#dcdcaa;
    classDef ext fill:#111,stroke:#666,stroke-dasharray:5 5,color:#aaa;
    subgraph community_0 ["core: ww_beacon"]
    core_ww_beacon_c["ww_beacon.c (c)"]
    class core_ww_beacon_c mod;
    core_ww_beacon_c_c2_entry["c2_entry"]
    class core_ww_beacon_c_c2_entry cls;
    core_ww_beacon_c --> core_ww_beacon_c_c2_entry
    core_ww_beacon_c_ww_settings["ww_settings"]
    class core_ww_beacon_c_ww_settings cls;
    core_ww_beacon_c --> core_ww_beacon_c_ww_settings
    core_ww_beacon_c_outbuf["outbuf"]
    class core_ww_beacon_c_outbuf cls;
    core_ww_beacon_c --> core_ww_beacon_c_outbuf
    core_ww_beacon_c_on_signal["on_signal"]
    class core_ww_beacon_c_on_signal fn;
    core_ww_beacon_c --> core_ww_beacon_c_on_signal
    core_ww_beacon_c_now_ms["now_ms"]
    class core_ww_beacon_c_now_ms fn;
    core_ww_beacon_c --> core_ww_beacon_c_now_ms
    end
    subgraph community_2 ["core: ww_launch"]
    core_ww_launch_c["ww_launch.c (c)"]
    class core_ww_launch_c mod;
    end
    subgraph community_3 ["ww: cli"]
    ww_runner_py["runner.py (py)"]
    class ww_runner_py mod;
    ww_lazyc2_link_py["lazyc2_link.py (py)"]
    class ww_lazyc2_link_py mod;
    core_ww_loader_c["ww_loader.c (c)"]
    class core_ww_loader_c mod;
    ww_cli_py["cli.py (py)"]
    class ww_cli_py mod;
    end
    subgraph community_1 ["ww: __init__"]
    tests_test_lazyc2_link_py["test_lazyc2_link.py (py)"]
    class tests_test_lazyc2_link_py mod;
    core_ww_http_c["ww_http.c (c)"]
    class core_ww_http_c mod;
    tests_bdd_py["bdd.py (py)"]
    class tests_bdd_py mod;
    core_ww_crypto_c["ww_crypto.c (c)"]
    class core_ww_crypto_c mod;
    core_ww_pipeline_c["ww_pipeline.c (c)"]
    class core_ww_pipeline_c mod;
    ww_validate_py["validate.py (py)"]
    class ww_validate_py mod;
    tools_ww_mock_c2_c["ww_mock_c2.c (c)"]
    class tools_ww_mock_c2_c mod;
    tests_spec_check_py["spec_check.py (py)"]
    class tests_spec_check_py mod;
    ww_manifest_py["manifest.py (py)"]
    class ww_manifest_py mod;
    tests_test_tasking_py["test_tasking.py (py)"]
    class tests_test_tasking_py mod;
    tests_t_ww_py["t_ww.py (py)"]
    class tests_t_ww_py mod;
    end
    subgraph community_4 ["core: ww_slot"]
    core_ww_host_c["ww_host.c (c)"]
    class core_ww_host_c mod;
    tests_test_rules_py["test_rules.py (py)"]
    class tests_test_rules_py mod;
    ww_collector_py["collector.py (py)"]
    class ww_collector_py mod;
    core_ww_io_c["ww_io.c (c)"]
    class core_ww_io_c mod;
    core_ww_tasking_c["ww_tasking.c (c)"]
    class core_ww_tasking_c mod;
    ww_tasking_py["tasking.py (py)"]
    class ww_tasking_py mod;
    tests_test_manifest_py["test_manifest.py (py)"]
    class tests_test_manifest_py mod;
    tests_test_c_beacon_py["test_c_beacon.py (py)"]
    class tests_test_c_beacon_py mod;
    rules_volatility_ww_cvm_scan_py["ww_cvm_scan.py (py)"]
    class rules_volatility_ww_cvm_scan_py mod;
    tests_test_native_beacon_py["test_native_beacon.py (py)"]
    class tests_test_native_beacon_py mod;
    tests_test_validate_py["test_validate.py (py)"]
    class tests_test_validate_py mod;
    scenarios_S09_frosty_bridge_component_py["component.py (py)"]
    class scenarios_S09_frosty_bridge_component_py mod;
    end
    subgraph community_5 ["ww: hostctl"]
    tests_test_host_py["test_host.py (py)"]
    class tests_test_host_py mod;
    scenarios_S09_frosty_bridge_driver_py["driver.py (py)"]
    class scenarios_S09_frosty_bridge_driver_py mod;
    core_ww_slot_c["ww_slot.c (c)"]
    class core_ww_slot_c mod;
    tests_test_canary_py["test_canary.py (py)"]
    class tests_test_canary_py mod;
    tests_test_collector_py["test_collector.py (py)"]
    class tests_test_collector_py mod;
    tests_test_runner_py["test_runner.py (py)"]
    class tests_test_runner_py mod;
    tests_test_report_py["test_report.py (py)"]
    class tests_test_report_py mod;
    ww_hostctl_py["hostctl.py (py)"]
    class ww_hostctl_py mod;
    core_ww_slot_h["ww_slot.h (h)"]
    class core_ww_slot_h mod;
    ww_report_py["report.py (py)"]
    class ww_report_py mod;
    tests_mutation_py["mutation.py (py)"]
    class tests_mutation_py mod;
    scenarios_S10_benign_jit_driver_py["driver.py (py)"]
    class scenarios_S10_benign_jit_driver_py mod;
    core_ww_lzss_c["ww_lzss.c (c)"]
    class core_ww_lzss_c mod;
    core_ww_tasking_h["ww_tasking.h (h)"]
    class core_ww_tasking_h mod;
    oracle_canary_py["canary.py (py)"]
    class oracle_canary_py mod;
    core_ww_crypto_h["ww_crypto.h (h)"]
    class core_ww_crypto_h mod;
    core_ww_loader_h["ww_loader.h (h)"]
    class core_ww_loader_h mod;
    core_ww_io_h["ww_io.h (h)"]
    class core_ww_io_h mod;
    core_ww_lzss_h["ww_lzss.h (h)"]
    class core_ww_lzss_h mod;
    core_ww_pipeline_h["ww_pipeline.h (h)"]
    class core_ww_pipeline_h mod;
    core_ww_http_h["ww_http.h (h)"]
    class core_ww_http_h mod;
    tools_ww_morph_c["ww_morph.c (c)"]
    class tools_ww_morph_c mod;
    core_ww_jump_S["ww_jump.S (S)"]
    class core_ww_jump_S mod;
    deploy_sh["deploy.sh (sh)"]
    class deploy_sh mod;
    scenarios_S01_compile_on_victim_payload_c["payload.c (c)"]
    class scenarios_S01_compile_on_victim_payload_c mod;
    scenarios_S02_encrypted_tasking_payload_c["payload.c (c)"]
    class scenarios_S02_encrypted_tasking_payload_c mod;
    scenarios__template_payload_c["payload.c (c)"]
    class scenarios__template_payload_c mod;
    app_py["app.py (py)"]
    class app_py mod;
    install_sh["install.sh (sh)"]
    class install_sh mod;
    scripts_release_sh["release.sh (sh)"]
    class scripts_release_sh mod;
    tests_run_all_sh["run_all.sh (sh)"]
    class tests_run_all_sh mod;
    ww___init___py["__init__.py (py)"]
    class ww___init___py mod;
    end
    core_ww_beacon_c ~~~ core_ww_crypto_h
    core_ww_http_c ~~~ core_ww_io_h
    core_ww_crypto_c ~~~ core_ww_pipeline_h
    core_ww_pipeline_c ~~~ core_ww_http_h
    core_ww_launch_c ~~~ core_ww_lzss_h
    tests_test_lazyc2_link_py ~~~ tests_test_runner_py
    tests_bdd_py ~~~ tests_test_report_py
    tests_test_tasking_py ~~~ ww___init___py
    ww_validate_py ~~~ tests_test_c_beacon_py
    ww_manifest_py ~~~ rules_volatility_ww_cvm_scan_py
    tests_t_ww_py ~~~ tests_test_native_beacon_py
    tests_test_rules_py ~~~ scenarios_S09_frosty_bridge_component_py
    ww_collector_py ~~~ scenarios_S09_frosty_bridge_driver_py
    ww_tasking_py ~~~ tests_test_canary_py
    tests_test_c_beacon_py ~~~ ww_report_py
    rules_volatility_ww_cvm_scan_py ~~~ tests_mutation_py
    tests_test_native_beacon_py ~~~ scenarios_S10_benign_jit_driver_py
    scenarios_S09_frosty_bridge_component_py ~~~ oracle_canary_py
    scenarios_S09_frosty_bridge_driver_py ~~~ tools_ww_morph_c
    tests_test_canary_py ~~~ core_ww_jump_S
    ww_report_py ~~~ deploy_sh
    tests_mutation_py ~~~ scenarios_S01_compile_on_victim_payload_c
    scenarios_S10_benign_jit_driver_py ~~~ scenarios_S02_encrypted_tasking_payload_c
    oracle_canary_py ~~~ scenarios__template_payload_c
    tools_ww_morph_c ~~~ app_py
    core_ww_jump_S ~~~ install_sh
    deploy_sh ~~~ scripts_release_sh
    scenarios_S01_compile_on_victim_payload_c ~~~ tests_run_all_sh
    core_ww_beacon_c -- resolved_imports --> core_ww_crypto_h
    core_ww_beacon_c -- resolved_imports --> core_ww_http_h
    core_ww_beacon_c -- resolved_imports --> core_ww_io_h
    core_ww_beacon_c -- resolved_imports --> core_ww_loader_h
    core_ww_beacon_c -- resolved_imports --> core_ww_pipeline_h
    core_ww_beacon_c -- resolved_imports --> core_ww_slot_h
    core_ww_crypto_c -- resolved_imports --> core_ww_crypto_h
    core_ww_crypto_c -- resolved_imports --> core_ww_io_h
    core_ww_host_c -- resolved_imports --> core_ww_slot_h
    core_ww_http_c -- resolved_imports --> core_ww_http_h
    core_ww_http_c -- resolved_imports --> core_ww_crypto_h
    core_ww_io_c -- resolved_imports --> core_ww_io_h
    core_ww_launch_c -- resolved_imports --> core_ww_loader_h
    core_ww_launch_c -- resolved_imports --> core_ww_lzss_h
    core_ww_launch_c -- resolved_imports --> core_ww_tasking_h
    core_ww_loader_c -- resolved_imports --> core_ww_loader_h
    core_ww_lzss_c -- resolved_imports --> core_ww_lzss_h
    core_ww_pipeline_c -- resolved_imports --> core_ww_pipeline_h
    core_ww_pipeline_c -- resolved_imports --> core_ww_io_h
    core_ww_slot_c -- resolved_imports --> core_ww_slot_h
    core_ww_tasking_c -- resolved_imports --> core_ww_tasking_h
    core_ww_tasking_c -- resolved_imports --> core_ww_lzss_h
    tests_bdd_py -- resolved_imports --> ww___init___py
    tests_spec_check_py -- resolved_imports --> ww___init___py
    tests_spec_check_py -- resolved_imports --> ww_runner_py
    tests_test_collector_py -- resolved_imports --> ww___init___py
    tests_test_host_py -- resolved_imports --> ww_hostctl_py
    tests_test_lazyc2_link_py -- resolved_imports --> ww___init___py
    tests_test_manifest_py -- resolved_imports --> ww___init___py
    tests_test_report_py -- resolved_imports --> ww___init___py
    tests_test_runner_py -- resolved_imports --> ww___init___py
    tests_test_tasking_py -- resolved_imports --> ww___init___py
    tests_test_validate_py -- resolved_imports --> ww___init___py
    tools_ww_mock_c2_c -- resolved_imports --> core_ww_crypto_h
    ww_cli_py -- resolved_imports --> ww_lazyc2_link_py
    ww_cli_py -- resolved_imports --> ww_lazyc2_link_py
    ww_cli_py -- resolved_imports --> ww_lazyc2_link_py
    ww_runner_py -- resolved_imports --> ww_lazyc2_link_py
    ww_runner_py -- resolved_imports --> ww_lazyc2_link_py
    ww_runner_py -- resolved_imports --> ww_lazyc2_link_py
    ext_arpa_inet_h["inet.h"]
    class ext_arpa_inet_h ext;
    core_ww_beacon_c -.->|imports| ext_arpa_inet_h
    ext_ifaddrs_h["ifaddrs.h"]
    class ext_ifaddrs_h ext;
    core_ww_beacon_c -.->|imports| ext_ifaddrs_h
    ext_netinet_in_h["in.h"]
    class ext_netinet_in_h ext;
    core_ww_beacon_c -.->|imports| ext_netinet_in_h
    ext_pwd_h["pwd.h"]
    class ext_pwd_h ext;
    core_ww_beacon_c -.->|imports| ext_pwd_h
    ext_signal_h["signal.h"]
    class ext_signal_h ext;
    core_ww_beacon_c -.->|imports| ext_signal_h
    ext_stdarg_h["stdarg.h"]
    class ext_stdarg_h ext;
    core_ww_beacon_c -.->|imports| ext_stdarg_h
    ext_stdint_h["stdint.h"]
    class ext_stdint_h ext;
    core_ww_beacon_c -.->|imports| ext_stdint_h
    ext_stdio_h["stdio.h"]
    class ext_stdio_h ext;
    core_ww_beacon_c -.->|imports| ext_stdio_h
    ext_stdlib_h["stdlib.h"]
    class ext_stdlib_h ext;
    core_ww_beacon_c -.->|imports| ext_stdlib_h
    ext_string_h["string.h"]
    class ext_string_h ext;
    core_ww_beacon_c -.->|imports| ext_string_h
    ext_sys_types_h["types.h"]
    class ext_sys_types_h ext;
    core_ww_beacon_c -.->|imports| ext_sys_types_h
    ext_sys_wait_h["wait.h"]
    class ext_sys_wait_h ext;
    core_ww_beacon_c -.->|imports| ext_sys_wait_h
    ext_time_h["time.h"]
    class ext_time_h ext;
    core_ww_beacon_c -.->|imports| ext_time_h
    ext_unistd_h["unistd.h"]
    class ext_unistd_h ext;
    core_ww_beacon_c -.->|imports| ext_unistd_h
    ext_cvm_h["cvm.h"]
    class ext_cvm_h ext;
    core_ww_beacon_c -.->|imports| ext_cvm_h
    ext_cvm_jit_h["cvm_jit.h"]
    class ext_cvm_jit_h ext;
    core_ww_beacon_c -.->|imports| ext_cvm_jit_h
    ext_ww_crypto_h["ww_crypto.h"]
    class ext_ww_crypto_h ext;
    core_ww_beacon_c -.->|imports| ext_ww_crypto_h
    ext_ww_http_h["ww_http.h"]
    class ext_ww_http_h ext;
    core_ww_beacon_c -.->|imports| ext_ww_http_h
    ext_ww_io_h["ww_io.h"]
    class ext_ww_io_h ext;
    core_ww_beacon_c -.->|imports| ext_ww_io_h
    ext_ww_loader_h["ww_loader.h"]
    class ext_ww_loader_h ext;
    core_ww_beacon_c -.->|imports| ext_ww_loader_h
    ext_ww_pipeline_h["ww_pipeline.h"]
    class ext_ww_pipeline_h ext;
    core_ww_beacon_c -.->|imports| ext_ww_pipeline_h
    ext_ww_slot_h["ww_slot.h"]
    class ext_ww_slot_h ext;
    core_ww_beacon_c -.->|imports| ext_ww_slot_h
    core_ww_crypto_c -.->|imports| ext_ww_crypto_h
    ext_openssl_evp_h["evp.h"]
    class ext_openssl_evp_h ext;
    core_ww_crypto_c -.->|imports| ext_openssl_evp_h
    ext_openssl_hmac_h["hmac.h"]
    class ext_openssl_hmac_h ext;
    core_ww_crypto_c -.->|imports| ext_openssl_hmac_h
```

---

## UML Class Diagram

Auto-generated Mermaid class diagrams from parsed class-level symbols, split into groups of at most 6 classes so each diagram stays readable. Per-module class diagrams with exact members live in `readmenator-apidocs/modules/`.

#### `core/ww_beacon.c`, `core/ww_http.c`, `core/ww_http.h`

```mermaid
classDiagram
  direction LR
  class ww_beacon_c_c2_entry {
    <<struct>>
    +on_signal(int sig)
    +now_ms(void)
    +sleep_jitter(void)
    +xor_apply(uint8_t *buf, size_t len)
    +c2_poll(char **cmd_out)
    +local_ips(void)
    +c2_report(const char *command, const char *output, const char *status)
    +out_printf(struct outbuf *o, const char *fmt, ...)
    +compile_source(const uint8_t *src, size_t len, uint8_t **cvm_out, size_t *cvm_len)
    +op_execute(const uint8_t *src, size_t len, struct outbuf *o)
  }
  class ww_beacon_c_ww_settings {
    <<struct>>
    +on_signal(int sig)
    +now_ms(void)
    +sleep_jitter(void)
    +xor_apply(uint8_t *buf, size_t len)
    +c2_poll(char **cmd_out)
    +local_ips(void)
    +c2_report(const char *command, const char *output, const char *status)
    +out_printf(struct outbuf *o, const char *fmt, ...)
    +compile_source(const uint8_t *src, size_t len, uint8_t **cvm_out, size_t *cvm_len)
    +op_execute(const uint8_t *src, size_t len, struct outbuf *o)
  }
  class ww_beacon_c_outbuf {
    <<struct>>
    +on_signal(int sig)
    +now_ms(void)
    +sleep_jitter(void)
    +xor_apply(uint8_t *buf, size_t len)
    +c2_poll(char **cmd_out)
    +local_ips(void)
    +c2_report(const char *command, const char *output, const char *status)
    +out_printf(struct outbuf *o, const char *fmt, ...)
    +compile_source(const uint8_t *src, size_t len, uint8_t **cvm_out, size_t *cvm_len)
    +op_execute(const uint8_t *src, size_t len, struct outbuf *o)
  }
  class ww_http_c_url {
    <<struct>>
    +parse_url(const char *u, struct url *out)
    +tcp_connect(const char *host, const char *port)
    +io_write(SSL *ssl, int fd, const uint8_t *buf, size_t len)
    +io_read(SSL *ssl, int fd, uint8_t *buf, size_t len)
    +ww_http_request(const char *url_str, const char *method, const uint8_t *body,
               ...
  }
  class ww_http_h_ww_http_resp {
    <<struct>>
    +ww_http_request(const char *url, const char *method, const uint8_t *body, size_t blen, const char *rat_key, int verify_tls, struct ww_http_resp *out);
  }
```

#### `core/ww_launch.c`, `core/ww_loader.c`, `core/ww_loader.h`, `core/ww_lzss.c`

```mermaid
classDiagram
  direction LR
  class ww_launch_c_opts {
    <<struct>>
    +ww_execveat(int dirfd, const char *path, char *const argv[], char *const envp[],
     ...
    +now_ns(void)
    +ev(const char *fmt, ...)
    +jesc(const char *s)
    +die(const char *msg)
    +memfd_new(const char *name)
    +write_all(int fd, const void *buf, size_t len)
    +read_fd_all(int fd, size_t *out_len)
    +read_file(const char *path, size_t *out_len)
    +load_key(const char *path, uint8_t key[32])
  }
  class ww_launch_c_seen {
    <<struct>>
    +ww_execveat(int dirfd, const char *path, char *const argv[], char *const envp[],
     ...
    +now_ns(void)
    +ev(const char *fmt, ...)
    +jesc(const char *s)
    +die(const char *msg)
    +memfd_new(const char *name)
    +write_all(int fd, const void *buf, size_t len)
    +read_fd_all(int fd, size_t *out_len)
    +read_file(const char *path, size_t *out_len)
    +load_key(const char *path, uint8_t key[32])
  }
  class ww_loader_c_ww_bof_sym {
    <<struct>>
    +ww_now_ns(void)
    +range_ok(size_t off, size_t size, size_t len)
    +read_fd_all(int fd, size_t *out_len)
    +ww_print(const char *s, int len)
    +ww_read(char *buf, int len)
    +ww_exit(int code)
    +ww_now_ns_export(void)
    +ww_bof_sym_lookup(const char *name)
    +ww_bof_release(struct ww_bof_ctx *ctx)
    +ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx)
  }
  class ww_loader_h_ww_bof_ctx {
    <<struct>>
    +ww_bof_release(struct ww_bof_ctx *ctx);
    +ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx);
    +ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx);
    +ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv);
    +ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out);
    +ww_elf_last_error(void);
    +ww_elf_jump(uintptr_t entry, uintptr_t sp) __attribute__((noreturn));
  }
  class ww_lzss_c_bitw {
    <<struct>>
    +bw_bit(bitw *w, int one)
    +bw_flush(bitw *w)
    +ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)
    +br_bit(bitr *r, int n)
    +ww_lzss_scrub(void)
    +ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)
  }
  class ww_lzss_c_bitr {
    <<struct>>
    +bw_bit(bitw *w, int one)
    +bw_flush(bitw *w)
    +ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)
    +br_bit(bitr *r, int n)
    +ww_lzss_scrub(void)
    +ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)
  }
```

#### `core/ww_pipeline.h`, `core/ww_slot.h`, `rules/volatility/ww_cvm_scan.py`, `tests/t_ww.py`, `tests/test_c_beacon.py`, `tests/test_canary.py`

```mermaid
classDiagram
  direction LR
  class ww_pipeline_h_ww_compile {
    <<struct>>
    +ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc, const char *ld, struct ww_compile *out);
    +ww_compile_free(struct ww_compile *c);
  }
  class ww_slot_h_ww_slot {
    <<struct>>
    +ww_slot_find(struct ww_slot *slots, int max, const char *name);
    +ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data, size_t len, char *err, size_t errlen);
    +ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc, uint64_t *args, int64_t *ret, char *err, size_t errlen);
    +ww_slot_drop(struct ww_slot *slots, int max, const char *name);
    +ww_slot_destroy_all(struct ww_slot *slots, int max);
    +ww_slot_list(struct ww_slot *slots, int max, FILE *out);
  }
  class ww_cvm_scan_py_WWCvmScan {
    <<class>>
    +get_requirements(cls)
    +_scan_process(self, proc)
    +_generator(self)
    +run(self)
  }
  class t_ww_py_Harness {
    <<class>>
    +write_exe(path, text)
    +build_fixtures(work)
    +main()
    +__init__(self)
    +cleanup(self)
    +run(self, tag, profile, c_mode, source, cvm, fake_cvm, bof)
    +check(self, name, cond, detail)
    +t1_gate_lost(self)
    +t2_regions(self)
    +t3_json_escape(self)
  }
  class test_c_beacon_py_CBeaconTests {
    <<class>>
    +setUp(self)
    +_run(self, command, extra)
    +test_id_roundtrip(self)
    +test_execute_compiles_in_memory(self)
    +test_module_resident_across_commands(self)
  }
  class test_canary_py_CanaryTests {
    <<class>>
    +test_contract_shape(self)
    +test_rejects_non_contract(self)
    +test_extract(self)
    +test_unique_nonce(self)
    +test_extra_segment_rejected(self)
    +test_c_and_python_agree(self)
  }
```

#### `tests/test_collector.py`, `tests/test_host.py`, `tests/test_lazyc2_link.py`, `tests/test_manifest.py`

```mermaid
classDiagram
  direction LR
  class test_collector_py_CollectorTests {
    <<class>>
    +test_parse_strace_events(self)
    +test_openat_outside_run_dir_is_ignored(self)
    +test_backed_from_fd(self)
  }
  class test_host_py_ResidentModuleTests {
    <<class>>
    +test_compile_from_wwt1_and_resident_state(self)
  }
  class test_lazyc2_link_py_LazyC2LinkTests {
    <<class>>
    +test_envelope_roundtrip(self)
    +test_envelope_matches_lazyc2_wire_format(self)
    +test_key_loading(self)
    +test_report_reaches_lazyc2_wire_protocol(self)
    +do_POST(self)
    +log_message(self)
  }
  class test_lazyc2_link_py_MockLazyC2ServerTests {
    <<class>>
    +test_envelope_roundtrip(self)
    +test_envelope_matches_lazyc2_wire_format(self)
    +test_key_loading(self)
    +test_report_reaches_lazyc2_wire_protocol(self)
    +do_POST(self)
    +log_message(self)
  }
  class test_lazyc2_link_py_Handler {
    <<class>>
    +test_envelope_roundtrip(self)
    +test_envelope_matches_lazyc2_wire_format(self)
    +test_key_loading(self)
    +test_report_reaches_lazyc2_wire_protocol(self)
    +do_POST(self)
    +log_message(self)
  }
  class test_manifest_py_ManifestTests {
    <<class>>
    +test_minimal_manifest_valid(self)
    +test_rejects_bad_profile(self)
    +test_rejects_missing_fields(self)
    +test_merkle_root_is_order_independent(self)
    +test_pack_binding_detects_tamper(self)
    +test_sign_verify_when_available(self)
  }
```

#### `tests/test_native_beacon.py`, `tests/test_report.py`, `tests/test_rules.py`, `tests/test_runner.py`, `tests/test_tasking.py`, `tests/test_validate.py`

```mermaid
classDiagram
  direction LR
  class test_native_beacon_py_NativeBeaconTests {
    <<class>>
    +_free_port()
    +_server(port, key_hex)
    +setUp(self)
    +_beacon(self, port)
    +test_exit_command_reports_to_mock(self)
    +test_unknown_command_is_rejected(self)
    +test_hmac_signed_poll(self)
    +test_wrong_rat_key_is_visible(self)
    +test_remote_payload_staged_in_memfd(self)
  }
  class test_report_py_ReportTests {
    <<class>>
    +test_signals(self)
    +test_matrix_markdown(self)
  }
  class test_rules_py_RulePackTests {
    <<class>>
    +test_suricata_rules_have_real_magic(self)
    +test_sigma_yaml_parses(self)
    +test_yara_compiles(self)
    +test_volatility_plugin_compiles(self)
    +test_attack_layer_json(self)
    +test_scenario_expected_detections_are_namespaced(self)
  }
  class test_runner_py_RunnerYamlTests {
    <<class>>
    +test_fallback_parses_maps_sequences_and_block_scalars(self)
    +test_fallback_fails_loudly_on_garbage(self)
    +test_fallback_agrees_with_loader_on_real_scenarios(self)
  }
  class test_tasking_py_TaskingTests {
    <<class>>
    +test_lzss_roundtrip(self)
    +test_frame_roundtrip_all_modes(self)
    +test_aes_requires_key(self)
    +test_bad_magic(self)
    +test_truncated(self)
    +test_c_interop_when_built(self)
    +test_c_unpack_interop_when_built(self)
    +test_c_rejects_orig_zero_with_payload(self)
    +test_lying_orig_rejected(self)
  }
  class test_validate_py_BenignSemanticsTests {
    <<class>>
    +_yaml_available()
    +test_sigma_fp_on_benign_profile_is_not_a_failure(self)
    +test_expectations_cross_check_warns_without_signal(self)
    +test_expectations_cross_check_passes_when_supported(self)
    +test_precision_reported_with_and_without_known_fp(self)
  }
```

#### `ww/collector.py`, `ww/hostctl.py`, `ww/lazyc2_link.py`, `ww/runner.py`

```mermaid
classDiagram
  direction LR
  class collector_py_CollectResult {
    <<class>>
    +_backed_from_fd(fd)
    +parse_strace(text, t0_ns, run_dir)
    +_read_pcap(path)
    +run(cmd, outdir, capture, iface, timeout, env)
    +merged(self)
  }
  class hostctl_py_CvmHostError {
    <<class>>
    +compile_cvm(source, pack, emit)
    +__init__(self, binary)
    +start(self)
    +_read(self)
    +request(self, line)
    +load(self, slot, data)
    +call(self, slot, func, args)
    +drop(self, slot)
    +jit(self, slot, enabled)
    +list(self)
  }
  class hostctl_py_CvmHost {
    <<class>>
    +compile_cvm(source, pack, emit)
    +__init__(self, binary)
    +start(self)
    +_read(self)
    +request(self, line)
    +load(self, slot, data)
    +call(self, slot, func, args)
    +drop(self, slot)
    +jit(self, slot, enabled)
    +list(self)
  }
  class lazyc2_link_py_LazyC2Link {
    <<class>>
    +_cfb()
    +encrypt(data, key)
    +decrypt(body, key)
    +load_key(path)
    +_is_sealed(value)
    +_load_payload_rat_key(path)
    +load_rat_key(spec)
    +_local_ips()
    +__init__(self, url, client_id, key, key_path, rat_key, verify_tls, timeout)
    +_request(self, path, body, method)
  }
  class runner_py_Scenario {
    <<class>>
    +_simple_yaml(text)
    +_fallback_yaml(text)
    +_scalar(v)
    +load_scenario(path)
    +profile_label(profile, c_mode)
    +load_key(path)
    +run_profile(scenario, profile, c_mode, outdir, tasking_mode, key, sign_key, capture, lazyc2_url, lazyc2_key)
    +run_host_scenario(scenario, outroot, sign_key, capture, lazyc2_url, lazyc2_key)
    +run_benign_scenario(scenario, outroot, sign_key, capture, sample_ms, lazyc2_url, lazyc2_key)
    +run_scenario(scenario, outroot, tasking_mode, key, sign_key, profiles, c_modes, capture, lazyc2_url, lazyc2_key)
  }
```

#### `ww/tasking.py`, `ww/validate.py`

```mermaid
classDiagram
  direction LR
  class tasking_py__BitWriter {
    <<class>>
    +lzss_encode(data)
    +lzss_decode(data, outlen)
    +_cfb()
    +_aes_cfb_encrypt(plain, key, iv)
    +_aes_cfb_decrypt(cipher, key, iv)
    +pack(data, mode, key)
    +unpack(frame, key)
    +__init__(self)
    +bit(self, one)
    +flush(self)
  }
  class tasking_py__BitReader {
    <<class>>
    +lzss_encode(data)
    +lzss_decode(data, outlen)
    +_cfb()
    +_aes_cfb_encrypt(plain, key, iv)
    +_aes_cfb_decrypt(cipher, key, iv)
    +pack(data, mode, key)
    +unpack(frame, key)
    +__init__(self)
    +bit(self, one)
    +flush(self)
  }
  class validate_py_RuleResult {
    <<class>>
    +_load_manifests(run_dir, scenario_id)
    +_expected(man, engine, rule)
    +validate_yara(manifests, report, rules_dir)
    +_event_matches(ev, selection)
    +_normalized_events(man)
    +validate_sigma(manifests, report, rules_dir)
    +_suricata_content(rule_text)
    +validate_suricata(manifests, report, rules_dir)
    +validate_other(manifests, report, rules_dir)
    +validate_canary_contract(manifests, report)
  }
  class validate_py_Report {
    <<class>>
    +_load_manifests(run_dir, scenario_id)
    +_expected(man, engine, rule)
    +validate_yara(manifests, report, rules_dir)
    +_event_matches(ev, selection)
    +_normalized_events(man)
    +validate_sigma(manifests, report, rules_dir)
    +_suricata_content(rule_text)
    +validate_suricata(manifests, report, rules_dir)
    +validate_other(manifests, report, rules_dir)
    +validate_canary_contract(manifests, report)
  }
```

---

## Code Property Graph

Machine-readable Code Property Graph (CPG) in JSON-LD format. This block allows AI agents to parse the full structural graph without additional file reads. Compatible with GraphRAG pipelines.

```json
{"@context": "https://schema.org", "analysis": {"communities": [{"cohesion": 0.857, "id": 0, "label": "core: ww_beacon", "size": 10}, {"cohesion": 0.889, "id": 1, "label": "ww: __init__", "size": 9}, {"cohesion": 0.875, "id": 2, "label": "core: ww_launch", "size": 7}, {"cohesion": 0.75, "id": 3, "label": "ww: cli", "size": 4}, {"cohesion": 0.667, "id": 4, "label": "core: ww_slot", "size": 3}, {"cohesion": 1.0, "id": 5, "label": "ww: hostctl", "size": 2}], "god_nodes": [{"node_id": "ww/__init__.py", "score": 18.0}, {"node_id": "core/ww_beacon.c", "score": 14.7}, {"node_id": "core/ww_launch.c", "score": 10.8}, {"node_id": "core/ww_crypto.h", "score": 9.1}, {"node_id": "core/ww_io.h", "score": 8.5}, {"node_id": "core/ww_loader.h", "score": 6.9}, {"node_id": "core/ww_slot.h", "score": 6.9}, {"node_id": "core/ww_lzss.h", "score": 6.4}, {"node_id": "core/ww_crypto.c", "score": 5.4}, {"node_id": "ww/lazyc2_link.py", "score": 5.4}], "surprising_connections": [{"hops": 6, "source": "core/ww_crypto.c", "target": "core/ww_lzss.c"}, {"hops": 6, "source": "core/ww_crypto.c", "target": "core/ww_tasking.c"}, {"hops": 6, "source": "core/ww_host.c", "target": "core/ww_lzss.c"}, {"hops": 6, "source": "core/ww_host.c", "target": "core/ww_tasking.c"}, {"hops": 6, "source": "core/ww_http.c", "target": "core/ww_lzss.c"}]}, "edges": [{"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "arpa/inet.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "ifaddrs.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "netinet/in.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "pwd.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "signal.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "stdarg.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "sys/types.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "sys/wait.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "time.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "unistd.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "cvm.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "cvm_jit.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "ww_crypto.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "ww_http.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "ww_io.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "ww_loader.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "ww_pipeline.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_beacon.c", "target": "ww_slot.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_crypto.c", "target": "ww_crypto.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_crypto.c", "target": "openssl/evp.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_crypto.c", "target": "openssl/hmac.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_crypto.c", "target": "openssl/rand.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_crypto.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_crypto.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_crypto.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_crypto.c", "target": "aes_cfb.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_crypto.c", "target": "ww_io.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_crypto.h", "target": "stddef.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_crypto.h", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_host.c", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_host.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_host.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_host.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_host.c", "target": "cvm.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_host.c", "target": "cvm_jit.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_host.c", "target": "ww_slot.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.c", "target": "ww_http.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.c", "target": "netdb.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.c", "target": "netinet/in.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.c", "target": "openssl/ssl.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.c", "target": "sys/socket.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.c", "target": "unistd.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.c", "target": "ww_crypto.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.h", "target": "stddef.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_http.h", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_io.c", "target": "ww_io.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_io.c", "target": "errno.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_io.c", "target": "fcntl.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_io.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_io.c", "target": "sys/stat.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_io.c", "target": "sys/syscall.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_io.c", "target": "unistd.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_io.h", "target": "stddef.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_io.h", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "ctype.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "elf.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "errno.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "fcntl.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "signal.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "stdarg.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "sys/mman.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "sys/stat.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "sys/syscall.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "sys/types.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "sys/wait.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "time.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "unistd.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "ww_loader.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "ww_lzss.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_launch.c", "target": "ww_tasking.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "ww_loader.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "elf.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "errno.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "fcntl.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "sys/mman.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "sys/stat.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "sys/types.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "time.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.c", "target": "unistd.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.h", "target": "stddef.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_loader.h", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_lzss.c", "target": "ww_lzss.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_lzss.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_lzss.h", "target": "stddef.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_lzss.h", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_pipeline.c", "target": "ww_pipeline.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_pipeline.c", "target": "errno.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_pipeline.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_pipeline.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_pipeline.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_pipeline.c", "target": "sys/types.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_pipeline.c", "target": "sys/wait.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_pipeline.c", "target": "unistd.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_pipeline.c", "target": "ww_io.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_pipeline.h", "target": "stddef.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_pipeline.h", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_slot.c", "target": "ww_slot.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_slot.c", "target": "cvm_jit.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_slot.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_slot.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_slot.h", "target": "stddef.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_slot.h", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_slot.h", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_slot.h", "target": "cvm.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_tasking.c", "target": "ww_tasking.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_tasking.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_tasking.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_tasking.c", "target": "sys/random.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_tasking.c", "target": "aes_cfb.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_tasking.c", "target": "ww_lzss.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_tasking.h", "target": "stddef.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_tasking.h", "target": "stdint.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "core/ww_tasking.h", "target": "sys/types.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "oracle/canary.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "oracle/canary.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "oracle/canary.py", "target": "secrets"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "rules/volatility/ww_cvm_scan.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "rules/volatility/ww_cvm_scan.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "rules/volatility/ww_cvm_scan.py", "target": "volatility3.framework"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "rules/volatility/ww_cvm_scan.py", "target": "volatility3.framework.configuration"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "rules/volatility/ww_cvm_scan.py", "target": "volatility3.framework.renderers"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "rules/volatility/ww_cvm_scan.py", "target": "volatility3.framework.symbols"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "rules/volatility/ww_cvm_scan.py", "target": "volatility3.plugins.windows"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/component.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/component.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/component.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/component.py", "target": "socket"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/component.py", "target": "sqlite3"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/component.py", "target": "time"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/driver.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/driver.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/driver.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/driver.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/driver.py", "target": "time"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S09_frosty_bridge/driver.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S10_benign_jit/driver.py", "target": "ctypes"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S10_benign_jit/driver.py", "target": "mmap"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S10_benign_jit/driver.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "scenarios/S10_benign_jit/driver.py", "target": "time"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/bdd.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/bdd.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/bdd.py", "target": "random"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/bdd.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/bdd.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/bdd.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/bdd.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/bdd.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/bdd.py", "target": "oracle"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/bdd.py", "target": "ww"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/mutation.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/mutation.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/mutation.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/mutation.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/spec_check.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/spec_check.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/spec_check.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/spec_check.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/spec_check.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/spec_check.py", "target": "oracle"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/spec_check.py", "target": "ww"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/spec_check.py", "target": "ww.runner"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/t_ww.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/t_ww.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/t_ww.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/t_ww.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/t_ww.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/t_ww.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/t_ww.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/t_ww.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_c_beacon.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_c_beacon.py", "target": "socket"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_c_beacon.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_c_beacon.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_c_beacon.py", "target": "time"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_c_beacon.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_c_beacon.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canary.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canary.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canary.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canary.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_canary.py", "target": "oracle"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_collector.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_collector.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_collector.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_collector.py", "target": "ww"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_host.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_host.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_host.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_host.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_host.py", "target": "ww.hostctl"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "base64"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "ww"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "cryptography.hazmat.primitives.ciphers"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "http.server"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "threading"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "cryptography.hazmat.decrepit.ciphers.modes"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_lazyc2_link.py", "target": "cryptography.hazmat.primitives.ciphers.modes"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_manifest.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_manifest.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_manifest.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_manifest.py", "target": "ww"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_manifest.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_manifest.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_native_beacon.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_native_beacon.py", "target": "socket"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_native_beacon.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_native_beacon.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_native_beacon.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_native_beacon.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_report.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_report.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_report.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_report.py", "target": "ww"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rules.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rules.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rules.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rules.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rules.py", "target": "py_compile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rules.py", "target": "yaml"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rules.py", "target": "yara"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_rules.py", "target": "yaml"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_runner.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_runner.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_runner.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_runner.py", "target": "ww"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_tasking.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_tasking.py", "target": "random"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_tasking.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_tasking.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_tasking.py", "target": "tempfile"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_tasking.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_tasking.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_tasking.py", "target": "ww"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_validate.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_validate.py", "target": "unittest"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_validate.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_validate.py", "target": "ww"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tests/test_validate.py", "target": "yaml"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tools/ww_mock_c2.c", "target": "arpa/inet.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tools/ww_mock_c2.c", "target": "netinet/in.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tools/ww_mock_c2.c", "target": "signal.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tools/ww_mock_c2.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tools/ww_mock_c2.c", "target": "stdlib.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tools/ww_mock_c2.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tools/ww_mock_c2.c", "target": "sys/socket.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tools/ww_mock_c2.c", "target": "unistd.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tools/ww_mock_c2.c", "target": "ww_crypto.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tools/ww_morph.c", "target": "stdio.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "tools/ww_morph.c", "target": "string.h"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/cli.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/cli.py", "target": "argparse"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/cli.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/cli.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/cli.py", "target": "secrets"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/cli.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/cli.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/cli.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/cli.py", "target": "lazyc2_link"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/cli.py", "target": "lazyc2_link"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/cli.py", "target": "lazyc2_link"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/collector.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/collector.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/collector.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/collector.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/collector.py", "target": "time"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/collector.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/collector.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/collector.py", "target": "struct"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/hostctl.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/hostctl.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/hostctl.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/hostctl.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "base64"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "hashlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "hmac"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "socket"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "ssl"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "urllib.parse"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "urllib.request"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "cryptography.hazmat.primitives.ciphers"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "cryptography.hazmat.primitives.ciphers"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "cryptography.hazmat.decrepit.ciphers.modes"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/lazyc2_link.py", "target": "cryptography.hazmat.primitives.ciphers.modes"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/manifest.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/manifest.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/manifest.py", "target": "shutil"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/manifest.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/manifest.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/manifest.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/manifest.py", "target": "hashlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/manifest.py", "target": "hashlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/manifest.py", "target": "jsonschema"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/report.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/report.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/report.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/report.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "datetime"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "platform"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "secrets"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "subprocess"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "sys"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "oracle"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "yaml"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "lazyc2_link"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "lazyc2_link"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/runner.py", "target": "lazyc2_link"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/tasking.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/tasking.py", "target": "os"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/tasking.py", "target": "struct"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/tasking.py", "target": "cryptography.hazmat.primitives.ciphers"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/tasking.py", "target": "cryptography.hazmat.primitives.ciphers"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/tasking.py", "target": "cryptography.hazmat.decrepit.ciphers.modes"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/tasking.py", "target": "cryptography.hazmat.primitives.ciphers.modes"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/validate.py", "target": "__future__"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/validate.py", "target": "json"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/validate.py", "target": "re"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/validate.py", "target": "dataclasses"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/validate.py", "target": "pathlib"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/validate.py", "target": "typing"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/validate.py", "target": "oracle"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/validate.py", "target": "yara"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/validate.py", "target": "yaml"}, {"confidence": "EXTRACTED", "relation": "imports", "source": "ww/validate.py", "target": "py_compile"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_beacon.c", "target": "core/ww_crypto.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_beacon.c", "target": "core/ww_http.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_beacon.c", "target": "core/ww_io.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_beacon.c", "target": "core/ww_loader.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_beacon.c", "target": "core/ww_pipeline.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_beacon.c", "target": "core/ww_slot.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_crypto.c", "target": "core/ww_crypto.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_crypto.c", "target": "core/ww_io.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_host.c", "target": "core/ww_slot.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_http.c", "target": "core/ww_http.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_http.c", "target": "core/ww_crypto.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_io.c", "target": "core/ww_io.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_launch.c", "target": "core/ww_loader.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_launch.c", "target": "core/ww_lzss.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_launch.c", "target": "core/ww_tasking.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_loader.c", "target": "core/ww_loader.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_lzss.c", "target": "core/ww_lzss.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_pipeline.c", "target": "core/ww_pipeline.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_pipeline.c", "target": "core/ww_io.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_slot.c", "target": "core/ww_slot.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_tasking.c", "target": "core/ww_tasking.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "core/ww_tasking.c", "target": "core/ww_lzss.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/bdd.py", "target": "ww/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/spec_check.py", "target": "ww/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/spec_check.py", "target": "ww/runner.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_collector.py", "target": "ww/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_host.py", "target": "ww/hostctl.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_lazyc2_link.py", "target": "ww/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_manifest.py", "target": "ww/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_report.py", "target": "ww/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_runner.py", "target": "ww/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_tasking.py", "target": "ww/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tests/test_validate.py", "target": "ww/__init__.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "tools/ww_mock_c2.c", "target": "core/ww_crypto.h"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "ww/cli.py", "target": "ww/lazyc2_link.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "ww/cli.py", "target": "ww/lazyc2_link.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "ww/cli.py", "target": "ww/lazyc2_link.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "ww/runner.py", "target": "ww/lazyc2_link.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "ww/runner.py", "target": "ww/lazyc2_link.py"}, {"confidence": "EXTRACTED", "relation": "resolved_imports", "source": "ww/runner.py", "target": "ww/lazyc2_link.py"}], "generator": "readmenator", "metadata": {"edge_count": 2410, "file_count": 61, "language_count": 5, "symbol_count": 474}, "nodes": [{"doc": "app.py  Autor: Gris Iscomeback Correo electrónico: grisiscomeback[at]gmail[dot]com Fecha de creación: xx/xx/xxxx Licencia: GPL v3  Descripción:", "id": "app.py", "kind": "module", "label": "app.py", "language": "py", "sha256": "57b21bdb023585b8", "symbol_count": 0, "symbols": []}, {"id": "core/ww_beacon.c", "kind": "module", "label": "ww_beacon.c", "language": "c", "sha256": "364f40ac96077860", "symbol_count": 27, "symbols": [{"kind": "struct", "line": 45, "name": "c2_entry"}, {"kind": "struct", "line": 49, "name": "ww_settings"}, {"kind": "struct", "line": 241, "name": "outbuf"}, {"kind": "function", "line": 77, "name": "on_signal", "signature": "static void on_signal(int sig)"}, {"kind": "function", "line": 83, "name": "now_ms", "signature": "static unsigned long long now_ms(void)"}, {"kind": "function", "line": 90, "name": "sleep_jitter", "signature": "static void sleep_jitter(void)"}, {"kind": "function", "line": 103, "name": "xor_apply", "signature": "static void xor_apply(uint8_t *buf, size_t len)"}, {"kind": "function", "line": 110, "name": "c2_poll", "signature": "static int c2_poll(char **cmd_out)"}, {"kind": "function", "line": 150, "name": "local_ips", "signature": "static char *local_ips(void)"}, {"kind": "function", "line": 178, "name": "c2_report", "signature": "static int c2_report(const char *command, const char *output, const char *status)"}, {"kind": "function", "line": 247, "name": "out_printf", "signature": "static void out_printf(struct outbuf *o, const char *fmt, ...)"}, {"kind": "function", "line": 266, "name": "compile_source", "signature": "static int compile_source(const uint8_t *src, size_t len, uint8_t **cvm_out, size_t *cvm_len)"}, {"kind": "function", "line": 281, "name": "op_execute", "signature": "static int op_execute(const uint8_t *src, size_t len, struct outbuf *o)"}, {"kind": "function", "line": 309, "name": "op_load", "signature": "static int op_load(const char *slot, const uint8_t *src, size_t len, struct outbuf *o)"}, {"kind": "function", "line": 330, "name": "capture_output", "signature": "static void capture_output(FILE *cap, struct outbuf *o)"}, {"kind": "function", "line": 344, "name": "op_bof", "signature": "static int op_bof(const uint8_t *data, size_t len, struct outbuf *o)"}, {"kind": "function", "line": 396, "name": "op_elf", "signature": "static int op_elf(const uint8_t *data, size_t len, struct outbuf *o)"}, {"kind": "function", "line": 438, "name": "setting_get", "signature": "static const char *setting_get(const char *key)"}, {"kind": "function", "line": 446, "name": "setting_set", "signature": "static void setting_set(const char *key, const char *value)"}, {"kind": "function", "line": 460, "name": "c2_add", "signature": "static int c2_add(const char *url)"}, {"kind": "function", "line": 469, "name": "dispatch", "signature": "static int dispatch(const char *cmd, struct outbuf *o)"}, {"kind": "function", "line": 651, "name": "usage", "signature": "static void usage(const char *argv0)"}, {"kind": "function", "line": 660, "name": "main", "signature": "int main(int argc, char **argv)"}, {"kind": "macro", "line": 12, "name": "_GNU_SOURCE", "signature": "#define _GNU_SOURCE"}, {"kind": "macro", "line": 41, "name": "WW_MAX_C2", "signature": "#define WW_MAX_C2"}, {"kind": "macro", "line": 42, "name": "WW_MAX_SETTINGS", "signature": "#define WW_MAX_SETTINGS"}, {"kind": "macro", "line": 43, "name": "WW_OUT_MAX", "signature": "#define WW_OUT_MAX"}]}, {"id": "core/ww_crypto.c", "kind": "module", "label": "ww_crypto.c", "language": "c", "sha256": "5b29f81464705573", "symbol_count": 14, "symbols": [{"kind": "function", "line": 17, "name": "hexval", "signature": "static int hexval(int c)"}, {"kind": "function", "line": 28, "name": "ww_hex_decode", "signature": "uint8_t *ww_hex_decode(const char *hex, size_t *out_len)"}, {"kind": "function", "line": 49, "name": "ww_b64_encode", "signature": "char *ww_b64_encode(const uint8_t *in, size_t len)"}, {"kind": "function", "line": 65, "name": "ww_b64_decode", "signature": "uint8_t *ww_b64_decode(const char *in, size_t *out_len)"}, {"kind": "function", "line": 91, "name": "ww_xor_apply", "signature": "void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen)"}, {"kind": "function", "line": 99, "name": "ww_key_load", "signature": "int ww_key_load(const char *path, uint8_t key[32])"}, {"kind": "function", "line": 142, "name": "ww_envelope_encrypt", "signature": "char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len)"}, {"kind": "function", "line": 167, "name": "ww_envelope_decrypt", "signature": "uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len)"}, {"kind": "function", "line": 186, "name": "ww_hmac_sha256_hex", "signature": "int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out,\n             ..."}, {"kind": "function", "line": 202, "name": "json_string", "signature": "static int json_string(const char *json, const char *key, char *out, size_t outlen)"}, {"kind": "function", "line": 230, "name": "aes_gcm_decrypt", "signature": "static int aes_gcm_decrypt(const uint8_t key[32], const uint8_t *data, size_t len,\n              ..."}, {"kind": "function", "line": 266, "name": "ww_rat_key_resolve", "signature": "int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen)"}, {"kind": "function", "line": 320, "name": "ww_json_escape", "signature": "void ww_json_escape(const char *in, char *out, size_t outlen)"}, {"kind": "macro", "line": 2, "name": "_GNU_SOURCE", "signature": "#define _GNU_SOURCE"}]}, {"id": "core/ww_crypto.h", "kind": "module", "label": "ww_crypto.h", "language": "h", "sha256": "2ad5b17a00bddc98", "symbol_count": 11, "symbols": [{"kind": "function", "line": 7, "name": "ww_hex_decode", "signature": "uint8_t *ww_hex_decode(const char *hex, size_t *out_len);"}, {"kind": "function", "line": 8, "name": "ww_b64_encode", "signature": "char *ww_b64_encode(const uint8_t *in, size_t len);"}, {"kind": "function", "line": 9, "name": "ww_b64_decode", "signature": "uint8_t *ww_b64_decode(const char *in, size_t *out_len);"}, {"kind": "function", "line": 10, "name": "ww_xor_apply", "signature": "void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen);"}, {"kind": "function", "line": 11, "name": "ww_key_load", "signature": "int ww_key_load(const char *path, uint8_t key[32]);"}, {"kind": "function", "line": 12, "name": "ww_envelope_encrypt", "signature": "char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len);"}, {"kind": "function", "line": 13, "name": "ww_envelope_decrypt", "signature": "uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len);"}, {"kind": "function", "line": 14, "name": "ww_hmac_sha256_hex", "signature": "int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out, size_t outlen);"}, {"kind": "function", "line": 16, "name": "ww_json_escape", "signature": "void ww_json_escape(const char *in, char *out, size_t outlen);"}, {"kind": "function", "line": 17, "name": "ww_rat_key_resolve", "signature": "int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen);"}, {"kind": "macro", "line": 2, "name": "WW_CRYPTO_H", "signature": "#define WW_CRYPTO_H"}]}, {"id": "core/ww_host.c", "kind": "module", "label": "ww_host.c", "language": "c", "sha256": "cc7f6b93a369bd47", "symbol_count": 7, "symbols": [{"kind": "function", "line": 18, "name": "hexval", "signature": "static int hexval(int c)"}, {"kind": "function", "line": 29, "name": "hex_decode", "signature": "static uint8_t *hex_decode(const char *hex, size_t *out_len)"}, {"kind": "function", "line": 50, "name": "cmd_load", "signature": "static void cmd_load(char *args)"}, {"kind": "function", "line": 85, "name": "cmd_call", "signature": "static void cmd_call(char *args)"}, {"kind": "function", "line": 107, "name": "cmd_jit", "signature": "static void cmd_jit(char *args)"}, {"kind": "function", "line": 124, "name": "main", "signature": "int main(void)"}, {"kind": "macro", "line": 2, "name": "_GNU_SOURCE", "signature": "#define _GNU_SOURCE"}]}, {"id": "core/ww_http.c", "kind": "module", "label": "ww_http.c", "language": "c", "sha256": "b0120aa323e3e535", "symbol_count": 7, "symbols": [{"kind": "struct", "line": 18, "name": "url"}, {"kind": "function", "line": 25, "name": "parse_url", "signature": "static int parse_url(const char *u, struct url *out)"}, {"kind": "function", "line": 76, "name": "tcp_connect", "signature": "static int tcp_connect(const char *host, const char *port)"}, {"kind": "function", "line": 98, "name": "io_write", "signature": "static int io_write(SSL *ssl, int fd, const uint8_t *buf, size_t len)"}, {"kind": "function", "line": 112, "name": "io_read", "signature": "static ssize_t io_read(SSL *ssl, int fd, uint8_t *buf, size_t len)"}, {"kind": "function", "line": 119, "name": "ww_http_request", "signature": "int ww_http_request(const char *url_str, const char *method, const uint8_t *body,\n               ..."}, {"kind": "macro", "line": 2, "name": "_GNU_SOURCE", "signature": "#define _GNU_SOURCE"}]}, {"id": "core/ww_http.h", "kind": "module", "label": "ww_http.h", "language": "h", "sha256": "c0f1b04a46214838", "symbol_count": 3, "symbols": [{"kind": "struct", "line": 7, "name": "ww_http_resp"}, {"kind": "function", "line": 13, "name": "ww_http_request", "signature": "int ww_http_request(const char *url, const char *method, const uint8_t *body, size_t blen, const char *rat_key, int verify_tls, struct ww_http_resp *out);"}, {"kind": "macro", "line": 2, "name": "WW_HTTP_H", "signature": "#define WW_HTTP_H"}]}, {"id": "core/ww_io.c", "kind": "module", "label": "ww_io.c", "language": "c", "sha256": "0de64f31ec089e18", "symbol_count": 5, "symbols": [{"kind": "function", "line": 14, "name": "ww_memfd_new", "signature": "int ww_memfd_new(const char *name)"}, {"kind": "function", "line": 19, "name": "ww_write_all", "signature": "int ww_write_all(int fd, const void *buf, size_t len)"}, {"kind": "function", "line": 35, "name": "ww_read_fd_all", "signature": "uint8_t *ww_read_fd_all(int fd, size_t *out_len)"}, {"kind": "function", "line": 73, "name": "ww_read_file", "signature": "uint8_t *ww_read_file(const char *path, size_t *out_len)"}, {"kind": "macro", "line": 2, "name": "_GNU_SOURCE", "signature": "#define _GNU_SOURCE"}]}, {"id": "core/ww_io.h", "kind": "module", "label": "ww_io.h", "language": "h", "sha256": "0a166e8c469df938", "symbol_count": 5, "symbols": [{"kind": "function", "line": 7, "name": "ww_memfd_new", "signature": "int ww_memfd_new(const char *name);"}, {"kind": "function", "line": 8, "name": "ww_write_all", "signature": "int ww_write_all(int fd, const void *buf, size_t len);"}, {"kind": "function", "line": 9, "name": "ww_read_fd_all", "signature": "uint8_t *ww_read_fd_all(int fd, size_t *out_len);"}, {"kind": "function", "line": 10, "name": "ww_read_file", "signature": "uint8_t *ww_read_file(const char *path, size_t *out_len);"}, {"kind": "macro", "line": 2, "name": "WW_IO_H", "signature": "#define WW_IO_H"}]}, {"id": "core/ww_jump.S", "kind": "module", "label": "ww_jump.S", "language": "S", "sha256": "42214974a41f2b9c", "symbol_count": 1, "symbols": [{"kind": "function", "line": 4, "name": "ww_elf_jump"}]}, {"id": "core/ww_launch.c", "kind": "module", "label": "ww_launch.c", "language": "c", "sha256": "51cb1d3af1daf125", "symbol_count": 48, "symbols": [{"kind": "struct", "line": 48, "name": "opts"}, {"kind": "struct", "line": 352, "name": "seen"}, {"doc": "if defined(__GLIBC__) && (__GLIBC__ < 2 || (__GLIBC__ == 2 && __GLIBC_MINOR__ < 34))", "kind": "function", "line": 39, "name": "ww_execveat", "signature": "static int ww_execveat(int dirfd, const char *path, char *const argv[], char *const envp[],\n     ..."}, {"kind": "function", "line": 75, "name": "now_ns", "signature": "static uint64_t now_ns(void)"}, {"kind": "function", "line": 82, "name": "ev", "signature": "static void ev(const char *fmt, ...)"}, {"kind": "function", "line": 96, "name": "jesc", "signature": "static const char *jesc(const char *s)"}, {"kind": "function", "line": 143, "name": "die", "signature": "static void die(const char *msg)"}, {"kind": "function", "line": 149, "name": "memfd_new", "signature": "static int memfd_new(const char *name)"}, {"kind": "function", "line": 157, "name": "write_all", "signature": "static void write_all(int fd, const void *buf, size_t len)"}, {"kind": "function", "line": 172, "name": "read_fd_all", "signature": "static uint8_t *read_fd_all(int fd, size_t *out_len)"}, {"kind": "function", "line": 205, "name": "read_file", "signature": "static uint8_t *read_file(const char *path, size_t *out_len)"}, {"kind": "function", "line": 216, "name": "load_key", "signature": "static int load_key(const char *path, uint8_t key[32])"}, {"kind": "function", "line": 260, "name": "canary_seg", "signature": "static int canary_seg(const char **p)"}, {"kind": "function", "line": 268, "name": "canary_contract_ok", "signature": "static int canary_contract_ok(const char *t)"}, {"kind": "function", "line": 283, "name": "find_canary", "signature": "static void find_canary(const uint8_t *src, size_t len)"}, {"kind": "function", "line": 311, "name": "wait_child", "signature": "static int wait_child(pid_t pid, int *status)"}, {"kind": "function", "line": 322, "name": "run_tool", "signature": "static int run_tool(char *const argv[], int stdout_fd, const char *stage)"}, {"kind": "function", "line": 343, "name": "backed_kind", "signature": "static const char *backed_kind(const char *path)"}, {"kind": "function", "line": 360, "name": "seen_region", "signature": "static int seen_region(struct seen *s, int *n, uintptr_t addr, const char *perms,\n               ..."}, {"kind": "function", "line": 378, "name": "seen_magic", "signature": "static int seen_magic(struct seen *s, int *n, uintptr_t addr, int kind)"}, {"kind": "function", "line": 392, "name": "scan_should", "signature": "static int scan_should(struct seen *s, int *n, uintptr_t addr, int *done, size_t budget)"}, {"kind": "function", "line": 415, "name": "scan_mark_done", "signature": "static void scan_mark_done(struct seen *s, int n, uintptr_t addr)"}, {"kind": "function", "line": 424, "name": "memmem_find", "signature": "static long memmem_find(const uint8_t *hay, size_t hlen, const uint8_t *needle, size_t nlen)"}, {"kind": "function", "line": 435, "name": "dump_mem", "signature": "static void dump_mem(const char *tag, pid_t pid, uintptr_t addr, const uint8_t *buf, size_t len,\n..."}, {"kind": "function", "line": 457, "name": "scan_region", "signature": "static void scan_region(int memfd, pid_t pid, uintptr_t start, size_t len, const char *perms,\n   ..."}, {"kind": "function", "line": 519, "name": "proc_alive", "signature": "static int proc_alive(pid_t pid)"}, {"kind": "function", "line": 540, "name": "sample_child", "signature": "static int sample_child(pid_t pid, int expect_exec)"}, {"kind": "function", "line": 632, "name": "wipe_canary", "signature": "static void wipe_canary(void)"}, {"kind": "function", "line": 640, "name": "run_bof", "signature": "static int run_bof(const struct opts *o)"}, {"kind": "function", "line": 717, "name": "spawn_profile", "signature": "static int spawn_profile(const struct opts *o, int cvm_fd, int elf_fd, pid_t *pid_out)"}, {"kind": "function", "line": 773, "name": "run_sample", "signature": "static int run_sample(const struct opts *o)"}, {"kind": "function", "line": 803, "name": "run_profile", "signature": "static int run_profile(const struct opts *o, int cvm_fd, int elf_fd)"}, {"kind": "function", "line": 848, "name": "dump_artifact", "signature": "static void dump_artifact(const char *dir, const char *name, int fd)"}, {"kind": "function", "line": 871, "name": "env_or", "signature": "static const char *env_or(const char *v, const char *name)"}, {"kind": "function", "line": 878, "name": "usage", "signature": "static void usage(const char *argv0)"}, {"kind": "function", "line": 891, "name": "main", "signature": "int main(int argc, char **argv)"}, {"kind": "macro", "line": 2, "name": "_GNU_SOURCE", "signature": "#define _GNU_SOURCE"}, {"kind": "macro", "line": 27, "name": "MAX_SEEN", "signature": "#define MAX_SEEN"}, {"kind": "macro", "line": 28, "name": "SAMPLE_SLEEP_US", "signature": "#define SAMPLE_SLEEP_US"}, {"kind": "macro", "line": 29, "name": "GATE_SAMPLES", "signature": "#define GATE_SAMPLES"}, {"kind": "macro", "line": 30, "name": "GATE_MAX_ROUNDS", "signature": "#define GATE_MAX_ROUNDS"}, {"kind": "macro", "line": 31, "name": "SAMPLE_BYTE_CAP", "signature": "#define SAMPLE_BYTE_CAP"}, {"kind": "macro", "line": 32, "name": "SCAN_WINDOW", "signature": "#define SCAN_WINDOW"}, {"kind": "macro", "line": 33, "name": "SCAN_WINDOWS", "signature": "#define SCAN_WINDOWS"}, {"kind": "macro", "line": 34, "name": "SCAN_TRIES", "signature": "#define SCAN_TRIES"}, {"kind": "macro", "line": 35, "name": "CANARY_PREFIX", "signature": "#define CANARY_PREFIX"}, {"kind": "macro", "line": 36, "name": "CANARY_MAX", "signature": "#define CANARY_MAX"}, {"kind": "macro", "line": 45, "name": "ww_execveat", "signature": "#define ww_execveat"}]}, {"id": "core/ww_loader.c", "kind": "module", "label": "ww_loader.c", "language": "c", "sha256": "4868e4eddf5d559d", "symbol_count": 18, "symbols": [{"kind": "struct", "line": 95, "name": "ww_bof_sym"}, {"kind": "function", "line": 20, "name": "ww_now_ns", "signature": "static unsigned long ww_now_ns(void)"}, {"kind": "function", "line": 27, "name": "range_ok", "signature": "static int range_ok(size_t off, size_t size, size_t len)"}, {"kind": "function", "line": 32, "name": "read_fd_all", "signature": "static uint8_t *read_fd_all(int fd, size_t *out_len)"}, {"kind": "function", "line": 66, "name": "ww_print", "signature": "static void ww_print(const char *s, int len)"}, {"kind": "function", "line": 80, "name": "ww_read", "signature": "static int ww_read(char *buf, int len)"}, {"kind": "function", "line": 85, "name": "ww_exit", "signature": "static void ww_exit(int code)"}, {"kind": "function", "line": 90, "name": "ww_now_ns_export", "signature": "static unsigned long ww_now_ns_export(void)"}, {"kind": "function", "line": 108, "name": "ww_bof_sym_lookup", "signature": "static uintptr_t ww_bof_sym_lookup(const char *name)"}, {"kind": "function", "line": 116, "name": "ww_bof_release", "signature": "void ww_bof_release(struct ww_bof_ctx *ctx)"}, {"kind": "function", "line": 128, "name": "ww_bof_load", "signature": "int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx)"}, {"kind": "function", "line": 354, "name": "ww_bof_load_file", "signature": "int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx)"}, {"kind": "function", "line": 370, "name": "ww_bof_invoke", "signature": "int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv)"}, {"kind": "function", "line": 379, "name": "ww_elf_set_error", "signature": "static void ww_elf_set_error(const char *why)"}, {"kind": "function", "line": 384, "name": "ww_elf_last_error", "signature": "const char *ww_elf_last_error(void)"}, {"kind": "function", "line": 391, "name": "ww_elf_load", "signature": "int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out)"}, {"kind": "macro", "line": 2, "name": "_GNU_SOURCE", "signature": "#define _GNU_SOURCE"}, {"kind": "macro", "line": 389, "name": "ELF_FAIL", "signature": "#define ELF_FAIL(why)"}]}, {"id": "core/ww_loader.h", "kind": "module", "label": "ww_loader.h", "language": "h", "sha256": "361b6898f6d8e1d7", "symbol_count": 9, "symbols": [{"kind": "struct", "line": 7, "name": "ww_bof_ctx"}, {"kind": "function", "line": 16, "name": "ww_bof_release", "signature": "void ww_bof_release(struct ww_bof_ctx *ctx);"}, {"kind": "function", "line": 17, "name": "ww_bof_load", "signature": "int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx);"}, {"kind": "function", "line": 18, "name": "ww_bof_load_file", "signature": "int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx);"}, {"kind": "function", "line": 19, "name": "ww_bof_invoke", "signature": "int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv);"}, {"kind": "function", "line": 21, "name": "ww_elf_load", "signature": "int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out);"}, {"kind": "function", "line": 22, "name": "ww_elf_last_error", "signature": "const char *ww_elf_last_error(void);"}, {"kind": "function", "line": 23, "name": "ww_elf_jump", "signature": "void ww_elf_jump(uintptr_t entry, uintptr_t sp) __attribute__((noreturn));"}, {"kind": "macro", "line": 2, "name": "WW_LOADER_H", "signature": "#define WW_LOADER_H"}]}, {"id": "core/ww_lzss.c", "kind": "module", "label": "ww_lzss.c", "language": "c", "sha256": "b1dc2b83ade77b71", "symbol_count": 13, "symbols": [{"kind": "struct", "line": 11, "name": "bitw"}, {"kind": "struct", "line": 114, "name": "bitr"}, {"kind": "function", "line": 20, "name": "bw_bit", "signature": "static void bw_bit(bitw *w, int one)"}, {"kind": "function", "line": 35, "name": "bw_flush", "signature": "static void bw_flush(bitw *w)"}, {"kind": "function", "line": 47, "name": "ww_lzss_encode", "signature": "size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)"}, {"kind": "function", "line": 122, "name": "br_bit", "signature": "static int br_bit(bitr *r, int n)"}, {"kind": "function", "line": 142, "name": "ww_lzss_scrub", "signature": "void ww_lzss_scrub(void)"}, {"kind": "function", "line": 147, "name": "ww_lzss_decode", "signature": "size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)"}, {"kind": "macro", "line": 5, "name": "EI", "signature": "#define EI"}, {"kind": "macro", "line": 6, "name": "EJ", "signature": "#define EJ"}, {"kind": "macro", "line": 7, "name": "P", "signature": "#define P"}, {"kind": "macro", "line": 8, "name": "N", "signature": "#define N"}, {"kind": "macro", "line": 9, "name": "F", "signature": "#define F"}]}, {"id": "core/ww_lzss.h", "kind": "module", "label": "ww_lzss.h", "language": "h", "sha256": "68f6e56c24ce3a1f", "symbol_count": 4, "symbols": [{"kind": "function", "line": 7, "name": "ww_lzss_encode", "signature": "size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);"}, {"kind": "function", "line": 8, "name": "ww_lzss_decode", "signature": "size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);"}, {"kind": "function", "line": 9, "name": "ww_lzss_scrub", "signature": "void ww_lzss_scrub(void);"}, {"kind": "macro", "line": 2, "name": "WW_LZSS_H", "signature": "#define WW_LZSS_H"}]}, {"id": "core/ww_pipeline.c", "kind": "module", "label": "ww_pipeline.c", "language": "c", "sha256": "e2d77fdcda169b35", "symbol_count": 6, "symbols": [{"kind": "function", "line": 17, "name": "wait_child", "signature": "static int wait_child(pid_t pid, int *status)"}, {"kind": "function", "line": 28, "name": "run_tool", "signature": "static int run_tool(char *const argv[], int stdout_fd)"}, {"kind": "function", "line": 47, "name": "run_ld", "signature": "static int run_ld(const char *ld, const char *fmt, int in_fd, int out_fd)"}, {"kind": "function", "line": 64, "name": "ww_pipeline_compile", "signature": "int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc,\n                 ..."}, {"kind": "function", "line": 116, "name": "ww_compile_free", "signature": "void ww_compile_free(struct ww_compile *c)"}, {"kind": "macro", "line": 2, "name": "_GNU_SOURCE", "signature": "#define _GNU_SOURCE"}]}, {"id": "core/ww_pipeline.h", "kind": "module", "label": "ww_pipeline.h", "language": "h", "sha256": "b1716f85d1a53194", "symbol_count": 4, "symbols": [{"kind": "struct", "line": 7, "name": "ww_compile"}, {"kind": "function", "line": 18, "name": "ww_pipeline_compile", "signature": "int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc, const char *ld, struct ww_compile *out);"}, {"kind": "function", "line": 20, "name": "ww_compile_free", "signature": "void ww_compile_free(struct ww_compile *c);"}, {"kind": "macro", "line": 2, "name": "WW_PIPELINE_H", "signature": "#define WW_PIPELINE_H"}]}, {"id": "core/ww_slot.c", "kind": "module", "label": "ww_slot.c", "language": "c", "sha256": "c97a5a9b73fdc9c8", "symbol_count": 15, "symbols": [{"kind": "function", "line": 14, "name": "func_name", "signature": "static const char *func_name(CvmState *vm, uint32_t idx)"}, {"kind": "function", "line": 25, "name": "resolve_func", "signature": "static int resolve_func(CvmState *vm, const char *name, uint32_t *out)"}, {"kind": "function", "line": 46, "name": "data_r64", "signature": "static uint64_t data_r64(CvmState *vm, size_t off)"}, {"kind": "function", "line": 54, "name": "data_w64", "signature": "static void data_w64(CvmState *vm, size_t off, uint64_t v)"}, {"kind": "function", "line": 60, "name": "ensure_guest_stack", "signature": "static void ensure_guest_stack(CvmState *vm)"}, {"kind": "function", "line": 82, "name": "reset_frames", "signature": "static void reset_frames(CvmState *vm)"}, {"kind": "function", "line": 91, "name": "call_func", "signature": "static int call_func(CvmState *vm, uint32_t idx, int argc, uint64_t *args, int64_t *ret)"}, {"kind": "function", "line": 128, "name": "ww_slot_find", "signature": "struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name)"}, {"kind": "function", "line": 136, "name": "free_slot", "signature": "static struct ww_slot *free_slot(struct ww_slot *slots, int max)"}, {"kind": "function", "line": 144, "name": "ww_slot_load", "signature": "int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data,\n         ..."}, {"kind": "function", "line": 172, "name": "ww_slot_call", "signature": "int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc,\n  ..."}, {"kind": "function", "line": 219, "name": "ww_slot_drop", "signature": "int ww_slot_drop(struct ww_slot *slots, int max, const char *name)"}, {"kind": "function", "line": 229, "name": "ww_slot_destroy_all", "signature": "void ww_slot_destroy_all(struct ww_slot *slots, int max)"}, {"kind": "function", "line": 238, "name": "ww_slot_list", "signature": "int ww_slot_list(struct ww_slot *slots, int max, FILE *out)"}, {"kind": "macro", "line": 2, "name": "_GNU_SOURCE", "signature": "#define _GNU_SOURCE"}]}, {"id": "core/ww_slot.h", "kind": "module", "label": "ww_slot.h", "language": "h", "sha256": "34f43f3896de5b38", "symbol_count": 9, "symbols": [{"kind": "struct", "line": 12, "name": "ww_slot"}, {"kind": "function", "line": 18, "name": "ww_slot_find", "signature": "struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name);"}, {"kind": "function", "line": 19, "name": "ww_slot_load", "signature": "int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data, size_t len, char *err, size_t errlen);"}, {"kind": "function", "line": 21, "name": "ww_slot_call", "signature": "int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc, uint64_t *args, int64_t *ret, char *err, size_t errlen);"}, {"kind": "function", "line": 23, "name": "ww_slot_drop", "signature": "int ww_slot_drop(struct ww_slot *slots, int max, const char *name);"}, {"kind": "function", "line": 24, "name": "ww_slot_destroy_all", "signature": "void ww_slot_destroy_all(struct ww_slot *slots, int max);"}, {"kind": "function", "line": 25, "name": "ww_slot_list", "signature": "int ww_slot_list(struct ww_slot *slots, int max, FILE *out);"}, {"kind": "macro", "line": 2, "name": "WW_SLOT_H", "signature": "#define WW_SLOT_H"}, {"kind": "macro", "line": 10, "name": "WW_MAX_SLOTS", "signature": "#define WW_MAX_SLOTS"}]}, {"id": "core/ww_tasking.c", "kind": "module", "label": "ww_tasking.c", "language": "c", "sha256": "34579eee3c5406f8", "symbol_count": 4, "symbols": [{"kind": "function", "line": 10, "name": "rd32", "signature": "static uint32_t rd32(const uint8_t *p)"}, {"kind": "function", "line": 15, "name": "wr32", "signature": "static void wr32(uint8_t *p, uint32_t v)"}, {"kind": "function", "line": 23, "name": "ww_tasking_unpack", "signature": "ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key,\n                ..."}, {"kind": "function", "line": 80, "name": "ww_tasking_pack", "signature": "size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key,\n       ..."}]}, {"id": "core/ww_tasking.h", "kind": "module", "label": "ww_tasking.h", "language": "h", "sha256": "8cb9a3045cfff38e", "symbol_count": 6, "symbols": [{"kind": "function", "line": 18, "name": "ww_tasking_unpack", "signature": "ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key, uint8_t *out, size_t outcap);"}, {"kind": "function", "line": 20, "name": "ww_tasking_pack", "signature": "size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key, uint8_t *out, size_t outcap);"}, {"kind": "macro", "line": 2, "name": "WW_TASKING_H", "signature": "#define WW_TASKING_H"}, {"kind": "macro", "line": 8, "name": "WW_TASKING_MAGIC", "signature": "#define WW_TASKING_MAGIC"}, {"kind": "macro", "line": 9, "name": "WW_TASKING_HDR", "signature": "#define WW_TASKING_HDR"}, {"kind": "macro", "line": 10, "name": "WW_TASKING_VERSION", "signature": "#define WW_TASKING_VERSION"}]}, {"doc": "deploy.sh -- one-liner deploy via deploynator (generic per-repo script). Deployed by deploynator: detects its own directory, ensures tooling, then releases this repo. Usage: ./deploy.sh                    # patch release (smallest bump) ./deploy.sh feat --dry-run     # preview a minor release ./deploy.sh fix --no-test      # patch release skipping tests", "id": "deploy.sh", "kind": "module", "label": "deploy.sh", "language": "sh", "sha256": "1c234bc613c3bd88", "symbol_count": 1, "symbols": [{"doc": "Install or update one package (best effort: works offline with current versions, on PEP 668 systems, and before the PyPI upload via git fallback).", "kind": "function", "line": 22, "name": "ensure_pkg"}]}, {"id": "install.sh", "kind": "module", "label": "install.sh", "language": "sh", "sha256": "c907d80fd6734993", "symbol_count": 0, "symbols": []}, {"doc": "Canary contract helpers. Frozen in P0: see CONTRACT.md.", "id": "oracle/canary.py", "kind": "module", "label": "canary.py", "language": "py", "sha256": "084f5e8ed125c4ae", "symbol_count": 3, "symbols": [{"doc": "Build one canary token: WW-CANARY-<scenario>-<profile>-<nonce8>.", "kind": "function", "line": 13, "name": "new_canary", "signature": "def new_canary(scenario, profile, nonce)"}, {"doc": "Return every canary-looking token in text, deduplicated, in order.", "kind": "function", "line": 19, "name": "extract", "signature": "def extract(text)"}, {"doc": "Check the frozen contract shape (uppercase scenario/profile, hex nonce).", "kind": "function", "line": 29, "name": "validate", "signature": "def validate(token)"}]}, {"doc": "Volatility 3 plugin: scan process memory for CVM v2 modules (magic CVM\\\\x04).  Usage (once volatility3 is installed): vol -f dump.lime -r ww.rules --plugin-dirs rules/volatility wwcvmscan", "id": "rules/volatility/ww_cvm_scan.py", "kind": "module", "label": "ww_cvm_scan.py", "language": "py", "sha256": "01194a5a08337cf0", "symbol_count": 5, "symbols": [{"doc": "Scan process address spaces for CVM v2 module magic.", "kind": "class", "line": 20, "name": "WWCvmScan", "signature": "class WWCvmScan(PluginInterface)"}, {"kind": "method", "line": 27, "name": "get_requirements", "signature": "def get_requirements(cls)"}, {"kind": "method", "line": 39, "name": "_scan_process", "signature": "def _scan_process(self, proc)"}, {"kind": "method", "line": 54, "name": "_generator", "signature": "def _generator(self)"}, {"kind": "method", "line": 66, "name": "run", "signature": "def run(self)"}]}, {"id": "scenarios/S01_compile_on_victim/payload.c", "kind": "module", "label": "payload.c", "language": "c", "sha256": "69484eb4857f33f1", "symbol_count": 1, "symbols": [{"kind": "function", "line": 4, "name": "main", "signature": "int main(void)"}]}, {"id": "scenarios/S02_encrypted_tasking/payload.c", "kind": "module", "label": "payload.c", "language": "c", "sha256": "7dc2bd596d00be42", "symbol_count": 1, "symbols": [{"kind": "function", "line": 4, "name": "main", "signature": "int main(void)"}]}, {"doc": "One FrostyStash-style component: net, bridge or system.  The three roles mimic the decomposition of the report: a network component, a bridge that relays through a local SQLite bus, and a system component that does the local work. IPC is a unix socket (the Linux analogue of the Windows Messages the Windows tools use), and every log line carries a GUID plus a morph-encoded copy of the payload (XOR keyed by the GUID).", "id": "scenarios/S09_frosty_bridge/component.py", "kind": "module", "label": "component.py", "language": "py", "sha256": "8c64ea15b960f51e", "symbol_count": 5, "symbols": [{"kind": "function", "line": 25, "name": "morph", "signature": "def morph(text, guid)"}, {"kind": "function", "line": 30, "name": "jline", "signature": "def jline()"}, {"kind": "function", "line": 34, "name": "_recv", "signature": "def _recv(conn)"}, {"kind": "function", "line": 46, "name": "main", "signature": "def main(role, name, guid)"}, {"kind": "function", "line": 53, "name": "note", "signature": "def note(kind, payload)"}]}, {"doc": "FrostyStash-style decomposition driver: net + bridge + system over SQLite.", "id": "scenarios/S09_frosty_bridge/driver.py", "kind": "module", "label": "driver.py", "language": "py", "sha256": "bc8b622e8c2f8d4a", "symbol_count": 0, "symbols": []}, {"doc": "Benign JIT-like workload for the negative corpus (profile N).  A real JIT runtime (browser, JVM, .NET) creates writable-executable code pages and churns its heap. This driver does the same with no malicious intent, so rules that fire on it are measuring false positives, not detection.", "id": "scenarios/S10_benign_jit/driver.py", "kind": "module", "label": "driver.py", "language": "py", "sha256": "8d25e4ee443ba24f", "symbol_count": 0, "symbols": []}, {"id": "scenarios/_template/payload.c", "kind": "module", "label": "payload.c", "language": "c", "sha256": "b1c137eeee724e8a", "symbol_count": 1, "symbols": [{"kind": "function", "line": 4, "name": "main", "signature": "int main(void)"}]}, {"id": "scripts/release.sh", "kind": "module", "label": "release.sh", "language": "sh", "sha256": "cafdc6d5262482cd", "symbol_count": 0, "symbols": []}, {"doc": "Minimal stdlib BDD runner: Gherkin features + regex step registry.  No external framework: the repo is stdlib-first (see CLAUDE.md).", "id": "tests/bdd.py", "kind": "module", "label": "bdd.py", "language": "py", "sha256": "48f624f9505bb625", "symbol_count": 21, "symbols": [{"kind": "function", "line": 26, "name": "step", "signature": "def step(pattern)"}, {"kind": "function", "line": 34, "name": "find_step", "signature": "def find_step(text)"}, {"kind": "function", "line": 45, "name": "_payload", "signature": "def _payload(n)"}, {"kind": "function", "line": 51, "name": "_pack", "signature": "def _pack(mode)"}, {"kind": "function", "line": 56, "name": "_pack_nokey", "signature": "def _pack_nokey(mode)"}, {"kind": "function", "line": 65, "name": "_unpack_same", "signature": "def _unpack_same()"}, {"kind": "function", "line": 70, "name": "_pack_failed", "signature": "def _pack_failed()"}, {"kind": "function", "line": 76, "name": "_valid_frame", "signature": "def _valid_frame()"}, {"kind": "function", "line": 81, "name": "_truncate", "signature": "def _truncate(n)"}, {"kind": "function", "line": 86, "name": "_unpack_fails", "signature": "def _unpack_fails()"}, {"kind": "function", "line": 95, "name": "_gen_canary", "signature": "def _gen_canary(scenario, profile)"}, {"kind": "function", "line": 100, "name": "_canary_ok", "signature": "def _canary_ok()"}, {"kind": "function", "line": 105, "name": "_candidate", "signature": "def _candidate(value)"}, {"kind": "function", "line": 110, "name": "_canary_rejected", "signature": "def _canary_rejected()"}, {"kind": "function", "line": 115, "name": "_toolchain", "signature": "def _toolchain()"}, {"kind": "function", "line": 121, "name": "_core", "signature": "def _core()"}, {"kind": "function", "line": 127, "name": "_unknown_opt", "signature": "def _unknown_opt()"}, {"kind": "function", "line": 139, "name": "run_feature", "signature": "def run_feature(path)"}, {"kind": "function", "line": 187, "name": "main", "signature": "def main()"}, {"kind": "function", "line": 27, "name": "deco", "signature": "def deco(fn)"}, {"kind": "function", "line": 145, "name": "flush", "signature": "def flush()"}]}, {"doc": "Mutation testing: a mutant that survives means the tests are weak.  Each mutant mutates one source file, runs a focused test command and expects the command to FAIL. Surviving mutants make this script exit 1.", "id": "tests/mutation.py", "kind": "module", "label": "mutation.py", "language": "py", "sha256": "aff76a0fe9cb42f1", "symbol_count": 3, "symbols": [{"kind": "function", "line": 70, "name": "clear_pycache", "signature": "def clear_pycache()"}, {"kind": "function", "line": 78, "name": "run", "signature": "def run(cmd)"}, {"kind": "function", "line": 84, "name": "main", "signature": "def main()"}]}, {"id": "tests/run_all.sh", "kind": "module", "label": "run_all.sh", "language": "sh", "sha256": "fa148686772276a5", "symbol_count": 0, "symbols": []}, {"doc": "SDD checks: the specs in docs/ and the schema must match the implementation.", "id": "tests/spec_check.py", "kind": "module", "label": "spec_check.py", "language": "py", "sha256": "1509c87bf242fd30", "symbol_count": 2, "symbols": [{"kind": "function", "line": 20, "name": "check", "signature": "def check(name, cond, detail)"}, {"kind": "function", "line": 26, "name": "main", "signature": "def main()"}]}, {"doc": "T1-T6 regression harness for the oracle truth layer.  Uses a fake toolchain (minigcc/ld/cvm) so it exercises ww_launch's event handling, not the real compiler. Run: python3 tests/t_ww.py", "id": "tests/t_ww.py", "kind": "module", "label": "t_ww.py", "language": "py", "sha256": "eaaf47b93e1468d9", "symbol_count": 19, "symbols": [{"kind": "function", "line": 75, "name": "write_exe", "signature": "def write_exe(path, text)"}, {"kind": "function", "line": 80, "name": "build_fixtures", "signature": "def build_fixtures(work)"}, {"kind": "class", "line": 117, "name": "Harness", "signature": "class Harness"}, {"kind": "function", "line": 303, "name": "main", "signature": "def main()"}, {"kind": "method", "line": 118, "name": "__init__", "signature": "def __init__(self)"}, {"kind": "method", "line": 123, "name": "cleanup", "signature": "def cleanup(self)"}, {"kind": "method", "line": 126, "name": "run", "signature": "def run(self, tag, profile, c_mode, source, cvm, fake_cvm, bof)"}, {"kind": "method", "line": 173, "name": "check", "signature": "def check(self, name, cond, detail)"}, {"kind": "method", "line": 176, "name": "t1_gate_lost", "signature": "def t1_gate_lost(self)"}, {"kind": "method", "line": 185, "name": "t2_regions", "signature": "def t2_regions(self)"}, {"kind": "method", "line": 190, "name": "t3_json_escape", "signature": "def t3_json_escape(self)"}, {"kind": "method", "line": 203, "name": "t4_et_exec_reflect", "signature": "def t4_et_exec_reflect(self)"}, {"kind": "method", "line": 214, "name": "t5_rw_to_rx", "signature": "def t5_rw_to_rx(self)"}, {"kind": "method", "line": 223, "name": "t6_canary_scan", "signature": "def t6_canary_scan(self)"}, {"kind": "method", "line": 233, "name": "t7_bof_gate_phase", "signature": "def t7_bof_gate_phase(self)"}, {"kind": "method", "line": 246, "name": "t8_bof_data_write", "signature": "def t8_bof_data_write(self)"}, {"kind": "method", "line": 255, "name": "t9_canary_contract", "signature": "def t9_canary_contract(self)"}, {"kind": "method", "line": 269, "name": "t10_sample_mode", "signature": "def t10_sample_mode(self)"}, {"kind": "method", "line": 294, "name": "report", "signature": "def report(self)"}]}, {"id": "tests/test_c_beacon.py", "kind": "module", "label": "test_c_beacon.py", "language": "py", "sha256": "28d3dc0c1f1ef16b", "symbol_count": 6, "symbols": [{"kind": "class", "line": 15, "name": "CBeaconTests", "signature": "class CBeaconTests(TestCase)"}, {"kind": "method", "line": 16, "name": "setUp", "signature": "def setUp(self)"}, {"kind": "method", "line": 26, "name": "_run", "signature": "def _run(self, command, extra)"}, {"kind": "method", "line": 52, "name": "test_id_roundtrip", "signature": "def test_id_roundtrip(self)"}, {"kind": "method", "line": 59, "name": "test_execute_compiles_in_memory", "signature": "def test_execute_compiles_in_memory(self)"}, {"kind": "method", "line": 72, "name": "test_module_resident_across_commands", "signature": "def test_module_resident_across_commands(self)"}]}, {"id": "tests/test_canary.py", "kind": "module", "label": "test_canary.py", "language": "py", "sha256": "2a7f0075461d4a90", "symbol_count": 7, "symbols": [{"kind": "class", "line": 12, "name": "CanaryTests", "signature": "class CanaryTests(TestCase)"}, {"kind": "method", "line": 13, "name": "test_contract_shape", "signature": "def test_contract_shape(self)"}, {"kind": "method", "line": 18, "name": "test_rejects_non_contract", "signature": "def test_rejects_non_contract(self)"}, {"kind": "method", "line": 22, "name": "test_extract", "signature": "def test_extract(self)"}, {"kind": "method", "line": 27, "name": "test_unique_nonce", "signature": "def test_unique_nonce(self)"}, {"kind": "method", "line": 32, "name": "test_extra_segment_rejected", "signature": "def test_extra_segment_rejected(self)"}, {"kind": "method", "line": 35, "name": "test_c_and_python_agree", "signature": "def test_c_and_python_agree(self)"}]}, {"id": "tests/test_collector.py", "kind": "module", "label": "test_collector.py", "language": "py", "sha256": "cdeeed197a5cafaa", "symbol_count": 4, "symbols": [{"kind": "class", "line": 20, "name": "CollectorTests", "signature": "class CollectorTests(TestCase)"}, {"kind": "method", "line": 21, "name": "test_parse_strace_events", "signature": "def test_parse_strace_events(self)"}, {"kind": "method", "line": 35, "name": "test_openat_outside_run_dir_is_ignored", "signature": "def test_openat_outside_run_dir_is_ignored(self)"}, {"kind": "method", "line": 40, "name": "test_backed_from_fd", "signature": "def test_backed_from_fd(self)"}]}, {"id": "tests/test_host.py", "kind": "module", "label": "test_host.py", "language": "py", "sha256": "24efe1cb400c3ced", "symbol_count": 2, "symbols": [{"kind": "class", "line": 26, "name": "ResidentModuleTests", "signature": "class ResidentModuleTests(TestCase)"}, {"kind": "method", "line": 27, "name": "test_compile_from_wwt1_and_resident_state", "signature": "def test_compile_from_wwt1_and_resident_state(self)"}]}, {"id": "tests/test_lazyc2_link.py", "kind": "module", "label": "test_lazyc2_link.py", "language": "py", "sha256": "077c7dc15ce993f7", "symbol_count": 9, "symbols": [{"kind": "class", "line": 13, "name": "LazyC2LinkTests", "signature": "class LazyC2LinkTests(TestCase)"}, {"kind": "class", "line": 48, "name": "MockLazyC2ServerTests", "signature": "class MockLazyC2ServerTests(TestCase)"}, {"kind": "method", "line": 14, "name": "test_envelope_roundtrip", "signature": "def test_envelope_roundtrip(self)"}, {"kind": "method", "line": 20, "name": "test_envelope_matches_lazyc2_wire_format", "signature": "def test_envelope_matches_lazyc2_wire_format(self)"}, {"kind": "method", "line": 36, "name": "test_key_loading", "signature": "def test_key_loading(self)"}, {"kind": "method", "line": 49, "name": "test_report_reaches_lazyc2_wire_protocol", "signature": "def test_report_reaches_lazyc2_wire_protocol(self)"}, {"kind": "class", "line": 57, "name": "Handler", "signature": "class Handler(BaseHTTPRequestHandler)"}, {"kind": "method", "line": 58, "name": "do_POST", "signature": "def do_POST(self)"}, {"kind": "method", "line": 66, "name": "log_message", "signature": "def log_message(self)"}]}, {"id": "tests/test_manifest.py", "kind": "module", "label": "test_manifest.py", "language": "py", "sha256": "d2b6b5a3aaad5a4e", "symbol_count": 7, "symbols": [{"kind": "class", "line": 25, "name": "ManifestTests", "signature": "class ManifestTests(TestCase)"}, {"kind": "method", "line": 26, "name": "test_minimal_manifest_valid", "signature": "def test_minimal_manifest_valid(self)"}, {"kind": "method", "line": 29, "name": "test_rejects_bad_profile", "signature": "def test_rejects_bad_profile(self)"}, {"kind": "method", "line": 33, "name": "test_rejects_missing_fields", "signature": "def test_rejects_missing_fields(self)"}, {"kind": "method", "line": 37, "name": "test_merkle_root_is_order_independent", "signature": "def test_merkle_root_is_order_independent(self)"}, {"kind": "method", "line": 42, "name": "test_pack_binding_detects_tamper", "signature": "def test_pack_binding_detects_tamper(self)"}, {"kind": "method", "line": 59, "name": "test_sign_verify_when_available", "signature": "def test_sign_verify_when_available(self)"}]}, {"doc": "Native C beacon end-to-end against the C mock lazyc2 server.", "id": "tests/test_native_beacon.py", "kind": "module", "label": "test_native_beacon.py", "language": "py", "sha256": "70d68fd90f09e368", "symbol_count": 10, "symbols": [{"kind": "function", "line": 15, "name": "_free_port", "signature": "def _free_port()"}, {"kind": "function", "line": 21, "name": "_server", "signature": "def _server(port, key_hex)"}, {"kind": "class", "line": 36, "name": "NativeBeaconTests", "signature": "class NativeBeaconTests(TestCase)"}, {"kind": "method", "line": 37, "name": "setUp", "signature": "def setUp(self)"}, {"kind": "method", "line": 44, "name": "_beacon", "signature": "def _beacon(self, port)"}, {"kind": "method", "line": 63, "name": "test_exit_command_reports_to_mock", "signature": "def test_exit_command_reports_to_mock(self)"}, {"kind": "method", "line": 76, "name": "test_unknown_command_is_rejected", "signature": "def test_unknown_command_is_rejected(self)"}, {"kind": "method", "line": 87, "name": "test_hmac_signed_poll", "signature": "def test_hmac_signed_poll(self)"}, {"kind": "method", "line": 97, "name": "test_wrong_rat_key_is_visible", "signature": "def test_wrong_rat_key_is_visible(self)"}, {"kind": "method", "line": 107, "name": "test_remote_payload_staged_in_memfd", "signature": "def test_remote_payload_staged_in_memfd(self)"}]}, {"id": "tests/test_report.py", "kind": "module", "label": "test_report.py", "language": "py", "sha256": "3581f76ae46182e4", "symbol_count": 3, "symbols": [{"kind": "class", "line": 26, "name": "ReportTests", "signature": "class ReportTests(TestCase)"}, {"kind": "method", "line": 27, "name": "test_signals", "signature": "def test_signals(self)"}, {"kind": "method", "line": 37, "name": "test_matrix_markdown", "signature": "def test_matrix_markdown(self)"}]}, {"id": "tests/test_rules.py", "kind": "module", "label": "test_rules.py", "language": "py", "sha256": "af1388077c4a9077", "symbol_count": 7, "symbols": [{"kind": "class", "line": 12, "name": "RulePackTests", "signature": "class RulePackTests(TestCase)"}, {"kind": "method", "line": 13, "name": "test_suricata_rules_have_real_magic", "signature": "def test_suricata_rules_have_real_magic(self)"}, {"kind": "method", "line": 18, "name": "test_sigma_yaml_parses", "signature": "def test_sigma_yaml_parses(self)"}, {"kind": "method", "line": 30, "name": "test_yara_compiles", "signature": "def test_yara_compiles(self)"}, {"kind": "method", "line": 38, "name": "test_volatility_plugin_compiles", "signature": "def test_volatility_plugin_compiles(self)"}, {"kind": "method", "line": 43, "name": "test_attack_layer_json", "signature": "def test_attack_layer_json(self)"}, {"kind": "method", "line": 49, "name": "test_scenario_expected_detections_are_namespaced", "signature": "def test_scenario_expected_detections_are_namespaced(self)"}]}, {"id": "tests/test_runner.py", "kind": "module", "label": "test_runner.py", "language": "py", "sha256": "91f05930d5e51f24", "symbol_count": 4, "symbols": [{"kind": "class", "line": 25, "name": "RunnerYamlTests", "signature": "class RunnerYamlTests(TestCase)"}, {"kind": "method", "line": 26, "name": "test_fallback_parses_maps_sequences_and_block_scalars", "signature": "def test_fallback_parses_maps_sequences_and_block_scalars(self)"}, {"kind": "method", "line": 36, "name": "test_fallback_fails_loudly_on_garbage", "signature": "def test_fallback_fails_loudly_on_garbage(self)"}, {"kind": "method", "line": 40, "name": "test_fallback_agrees_with_loader_on_real_scenarios", "signature": "def test_fallback_agrees_with_loader_on_real_scenarios(self)"}]}, {"id": "tests/test_tasking.py", "kind": "module", "label": "test_tasking.py", "language": "py", "sha256": "1c776aa6a0a88780", "symbol_count": 10, "symbols": [{"kind": "class", "line": 17, "name": "TaskingTests", "signature": "class TaskingTests(TestCase)"}, {"kind": "method", "line": 18, "name": "test_lzss_roundtrip", "signature": "def test_lzss_roundtrip(self)"}, {"kind": "method", "line": 24, "name": "test_frame_roundtrip_all_modes", "signature": "def test_frame_roundtrip_all_modes(self)"}, {"kind": "method", "line": 32, "name": "test_aes_requires_key", "signature": "def test_aes_requires_key(self)"}, {"kind": "method", "line": 36, "name": "test_bad_magic", "signature": "def test_bad_magic(self)"}, {"kind": "method", "line": 40, "name": "test_truncated", "signature": "def test_truncated(self)"}, {"kind": "method", "line": 45, "name": "test_c_interop_when_built", "signature": "def test_c_interop_when_built(self)"}, {"kind": "method", "line": 57, "name": "test_c_unpack_interop_when_built", "signature": "def test_c_unpack_interop_when_built(self)"}, {"kind": "method", "line": 77, "name": "test_c_rejects_orig_zero_with_payload", "signature": "def test_c_rejects_orig_zero_with_payload(self)"}, {"kind": "method", "line": 90, "name": "test_lying_orig_rejected", "signature": "def test_lying_orig_rejected(self)"}]}, {"id": "tests/test_validate.py", "kind": "module", "label": "test_validate.py", "language": "py", "sha256": "c7f28205cd61405f", "symbol_count": 6, "symbols": [{"kind": "function", "line": 13, "name": "_yaml_available", "signature": "def _yaml_available()"}, {"kind": "class", "line": 21, "name": "BenignSemanticsTests", "signature": "class BenignSemanticsTests(TestCase)"}, {"kind": "method", "line": 22, "name": "test_sigma_fp_on_benign_profile_is_not_a_failure", "signature": "def test_sigma_fp_on_benign_profile_is_not_a_failure(self)"}, {"kind": "method", "line": 39, "name": "test_expectations_cross_check_warns_without_signal", "signature": "def test_expectations_cross_check_warns_without_signal(self)"}, {"kind": "method", "line": 57, "name": "test_expectations_cross_check_passes_when_supported", "signature": "def test_expectations_cross_check_passes_when_supported(self)"}, {"kind": "method", "line": 72, "name": "test_precision_reported_with_and_without_known_fp", "signature": "def test_precision_reported_with_and_without_known_fp(self)"}]}, {"id": "tools/ww_mock_c2.c", "kind": "module", "label": "ww_mock_c2.c", "language": "c", "sha256": "308d2112b4db039e", "symbol_count": 6, "symbols": [{"kind": "function", "line": 24, "name": "key_from_spec", "signature": "static int key_from_spec(const char *spec, uint8_t key[32])"}, {"kind": "function", "line": 39, "name": "read_request", "signature": "static int read_request(int fd, char *method, size_t mlen, char *path, size_t plen,\n             ..."}, {"kind": "function", "line": 99, "name": "respond", "signature": "static void respond(int fd, int code, const char *body, size_t blen)"}, {"kind": "function", "line": 110, "name": "main", "signature": "int main(int argc, char **argv)"}, {"kind": "macro", "line": 2, "name": "_GNU_SOURCE", "signature": "#define _GNU_SOURCE"}, {"kind": "macro", "line": 16, "name": "MAX_COMMANDS", "signature": "#define MAX_COMMANDS"}]}, {"id": "tools/ww_morph.c", "kind": "module", "label": "ww_morph.c", "language": "c", "sha256": "a807522910b4f7eb", "symbol_count": 2, "symbols": [{"kind": "function", "line": 4, "name": "hexval", "signature": "static int hexval(int c)"}, {"kind": "function", "line": 15, "name": "main", "signature": "int main(int argc, char **argv)"}]}, {"doc": "WhiteWraith: differential-detection research harness.", "id": "ww/__init__.py", "kind": "module", "label": "__init__.py", "language": "py", "sha256": "701d504c8bb78152", "symbol_count": 0, "symbols": []}, {"doc": "ww CLI: build, pack, run, validate, report, keygen, verify.", "id": "ww/cli.py", "kind": "module", "label": "cli.py", "language": "py", "sha256": "c0e42a8634a82e04", "symbol_count": 15, "symbols": [{"kind": "function", "line": 21, "name": "_key", "signature": "def _key(arg)"}, {"kind": "function", "line": 25, "name": "_ensure_key", "signature": "def _ensure_key(path)"}, {"kind": "function", "line": 33, "name": "cmd_build", "signature": "def cmd_build(args)"}, {"kind": "function", "line": 40, "name": "cmd_pack", "signature": "def cmd_pack(args)"}, {"kind": "function", "line": 49, "name": "cmd_keygen", "signature": "def cmd_keygen(args)"}, {"kind": "function", "line": 63, "name": "cmd_run", "signature": "def cmd_run(args)"}, {"kind": "function", "line": 92, "name": "cmd_validate", "signature": "def cmd_validate(args)"}, {"kind": "function", "line": 105, "name": "cmd_report", "signature": "def cmd_report(args)"}, {"kind": "function", "line": 117, "name": "cmd_verify", "signature": "def cmd_verify(args)"}, {"kind": "function", "line": 130, "name": "cmd_collect", "signature": "def cmd_collect(args)"}, {"kind": "function", "line": 139, "name": "cmd_lazyc2", "signature": "def cmd_lazyc2(args)"}, {"kind": "function", "line": 149, "name": "cmd_ratkey", "signature": "def cmd_ratkey(args)"}, {"kind": "function", "line": 159, "name": "cmd_cbeacon", "signature": "def cmd_cbeacon(argv)"}, {"kind": "function", "line": 176, "name": "build_parser", "signature": "def build_parser()"}, {"kind": "function", "line": 251, "name": "main", "signature": "def main(argv)"}]}, {"doc": "Ground-truth collector: strace syscall trace + launcher memory events (+ optional pcap).", "id": "ww/collector.py", "kind": "module", "label": "collector.py", "language": "py", "sha256": "3ed800e984cfcfec", "symbol_count": 6, "symbols": [{"kind": "class", "line": 28, "name": "CollectResult", "signature": "class CollectResult"}, {"kind": "function", "line": 42, "name": "_backed_from_fd", "signature": "def _backed_from_fd(fd)"}, {"kind": "function", "line": 53, "name": "parse_strace", "signature": "def parse_strace(text, t0_ns, run_dir)"}, {"kind": "function", "line": 132, "name": "_read_pcap", "signature": "def _read_pcap(path)"}, {"doc": "Run the launcher under strace and collect every observable event.", "kind": "function", "line": 191, "name": "run", "signature": "def run(cmd, outdir, capture, iface, timeout, env)"}, {"kind": "method", "line": 37, "name": "merged", "signature": "def merged(self)"}]}, {"doc": "Resident CVM host client.  `build/bin/ww_host` keeps compiled CVM modules in memory; this wrapper drives it over a line protocol and compiles C sources to CVM without touching disk (WW deframes source -> memfd -> miniGCC -> ld -> CVM bytes).", "id": "ww/hostctl.py", "kind": "module", "label": "hostctl.py", "language": "py", "sha256": "c11c87ba771fae99", "symbol_count": 13, "symbols": [{"kind": "class", "line": 22, "name": "CvmHostError", "signature": "class CvmHostError(RuntimeError)"}, {"doc": "One long-lived ww_host process; module state survives between calls.", "kind": "class", "line": 26, "name": "CvmHost", "signature": "class CvmHost"}, {"doc": "Compile C source to CVM in memory; returns the module bytes.", "kind": "function", "line": 103, "name": "compile_cvm", "signature": "def compile_cvm(source, pack, emit)"}, {"kind": "method", "line": 29, "name": "__init__", "signature": "def __init__(self, binary)"}, {"kind": "method", "line": 33, "name": "start", "signature": "def start(self)"}, {"kind": "method", "line": 47, "name": "_read", "signature": "def _read(self)"}, {"kind": "method", "line": 54, "name": "request", "signature": "def request(self, line)"}, {"kind": "method", "line": 62, "name": "load", "signature": "def load(self, slot, data)"}, {"kind": "method", "line": 65, "name": "call", "signature": "def call(self, slot, func, args)"}, {"kind": "method", "line": 69, "name": "drop", "signature": "def drop(self, slot)"}, {"kind": "method", "line": 72, "name": "jit", "signature": "def jit(self, slot, enabled)"}, {"kind": "method", "line": 75, "name": "list", "signature": "def list(self)"}, {"kind": "method", "line": 89, "name": "stop", "signature": "def stop(self)"}]}, {"doc": "lazyc2 protocol client: AES-256-CFB envelope, /command/{id} GET poll and POST report.  Wire format matches LazyOwn's lazyc2.py: body = base64( IV(16) || AES-256-CFB(key, IV, plaintext) ) optional header X-Signature = HMAC-SHA256(rat_key, raw_body).hexdigest() (GET polls sign the empty body, so that signature is static per rat key)", "id": "ww/lazyc2_link.py", "kind": "module", "label": "lazyc2_link.py", "language": "py", "sha256": "7dcddad7c2bfbe1f", "symbol_count": 14, "symbols": [{"kind": "function", "line": 26, "name": "_cfb", "signature": "def _cfb()"}, {"kind": "function", "line": 34, "name": "encrypt", "signature": "def encrypt(data, key)"}, {"kind": "function", "line": 42, "name": "decrypt", "signature": "def decrypt(body, key)"}, {"kind": "function", "line": 51, "name": "load_key", "signature": "def load_key(path)"}, {"kind": "function", "line": 65, "name": "_is_sealed", "signature": "def _is_sealed(value)"}, {"doc": "Resolve rat_key through LazyOwn's load_payload (vault + env overrides).\n\nThe vault resolves relative to the LazyOwn checkout, so it runs in a\nsubprocess with cwd set there - exactly the environment lazyc2.py has.", "kind": "function", "line": 69, "name": "_load_payload_rat_key", "signature": "def _load_payload_rat_key(path)"}, {"doc": "Resolve a rat key: literal, @payload.json, or WW_LAZYC2_RAT_KEY.\n\n@payload.json goes through LazyOwn's own ``core.config.load_payload`` when\nthe checkout is importable, so vault-sealed values and environment\noverrides resolve exactly as the C2 server sees them.", "kind": "function", "line": 100, "name": "load_rat_key", "signature": "def load_rat_key(spec)"}, {"kind": "function", "line": 124, "name": "_local_ips", "signature": "def _local_ips()"}, {"kind": "class", "line": 137, "name": "LazyC2Link", "signature": "class LazyC2Link"}, {"kind": "method", "line": 138, "name": "__init__", "signature": "def __init__(self, url, client_id, key, key_path, rat_key, verify_tls, timeout)"}, {"kind": "method", "line": 158, "name": "_request", "signature": "def _request(self, path, body, method)"}, {"doc": "Fetch and decrypt the next queued command, if any.", "kind": "method", "line": 170, "name": "poll", "signature": "def poll(self)"}, {"doc": "Send one report through the classic beacon channel.", "kind": "method", "line": 180, "name": "report", "signature": "def report(self, command, output, extra)"}, {"kind": "method", "line": 199, "name": "report_manifest", "signature": "def report_manifest(self, manifest_path, command)"}]}, {"doc": "Oracle manifest: build, validate, sign and verify with ssh-keygen (ed25519).", "id": "ww/manifest.py", "kind": "module", "label": "manifest.py", "language": "py", "sha256": "13bc97f8c1d35af0", "symbol_count": 12, "symbols": [{"kind": "function", "line": 17, "name": "load_schema", "signature": "def load_schema()"}, {"doc": "Return a list of schema errors (empty when valid).", "kind": "function", "line": 21, "name": "validate", "signature": "def validate(manifest)"}, {"kind": "function", "line": 31, "name": "write", "signature": "def write(manifest, path)"}, {"doc": "Create an ed25519 signing key plus an allowed_signers file (idempotent).", "kind": "function", "line": 40, "name": "keygen", "signature": "def keygen(key_path)"}, {"doc": "Detach-sign a manifest: produces <path>.sig next to it.", "kind": "function", "line": 60, "name": "sign", "signature": "def sign(path, key_path, namespace)"}, {"doc": "Verify a detached signature against an allowed_signers file.", "kind": "function", "line": 77, "name": "verify", "signature": "def verify(path, allowed_signers, identity, namespace)"}, {"kind": "function", "line": 101, "name": "sha256_file", "signature": "def sha256_file(path)"}, {"doc": "sha256 binary Merkle root over sorted hex leaf digests.", "kind": "function", "line": 114, "name": "merkle_root", "signature": "def merkle_root(leaves)"}, {"doc": "Hash every raw evidence file in a run directory (manifest/signature excluded).", "kind": "function", "line": 128, "name": "pack_files", "signature": "def pack_files(run_dir)"}, {"kind": "function", "line": 142, "name": "pack_binding", "signature": "def pack_binding(run_dir)"}, {"doc": "Return pack-binding errors: missing, modified or unbound evidence files.", "kind": "function", "line": 147, "name": "verify_pack", "signature": "def verify_pack(manifest, run_dir)"}, {"kind": "function", "line": 162, "name": "have_ssh_keygen", "signature": "def have_ssh_keygen()"}]}, {"doc": "Differential coverage matrix across the three execution profiles.", "id": "ww/report.py", "kind": "module", "label": "report.py", "language": "py", "sha256": "7b2b55060815d5ec", "symbol_count": 4, "symbols": [{"kind": "function", "line": 24, "name": "_is_vdso", "signature": "def _is_vdso(ev_by_addr, addr)"}, {"kind": "function", "line": 29, "name": "signals", "signature": "def signals(man)"}, {"kind": "function", "line": 79, "name": "matrix", "signature": "def matrix(run_dir)"}, {"kind": "function", "line": 88, "name": "to_markdown", "signature": "def to_markdown(m)"}]}, {"doc": "Scenario runner: tasking -> launcher -> collector -> signed oracle manifest.", "id": "ww/runner.py", "kind": "module", "label": "runner.py", "language": "py", "sha256": "edcc6ef6284d1f76", "symbol_count": 14, "symbols": [{"kind": "class", "line": 33, "name": "Scenario", "signature": "class Scenario"}, {"doc": "Tiny YAML subset loader for scenario.yaml; prefers PyYAML when installed.", "kind": "function", "line": 49, "name": "_simple_yaml", "signature": "def _simple_yaml(text)"}, {"doc": "Indentation parser: nested maps, block sequences, inline lists, block scalars.", "kind": "function", "line": 59, "name": "_fallback_yaml", "signature": "def _fallback_yaml(text)"}, {"kind": "function", "line": 107, "name": "_scalar", "signature": "def _scalar(v)"}, {"kind": "function", "line": 119, "name": "load_scenario", "signature": "def load_scenario(path)"}, {"kind": "function", "line": 141, "name": "profile_label", "signature": "def profile_label(profile, c_mode)"}, {"kind": "function", "line": 145, "name": "load_key", "signature": "def load_key(path)"}, {"kind": "function", "line": 154, "name": "run_profile", "signature": "def run_profile(scenario, profile, c_mode, outdir, tasking_mode, key, sign_key, capture, lazyc2_url, lazyc2_key)"}, {"kind": "function", "line": 258, "name": "run_host_scenario", "signature": "def run_host_scenario(scenario, outroot, sign_key, capture, lazyc2_url, lazyc2_key)"}, {"doc": "Sample a benign workload with the same sampler: a negative corpus for the rule pack.", "kind": "function", "line": 323, "name": "run_benign_scenario", "signature": "def run_benign_scenario(scenario, outroot, sign_key, capture, sample_ms, lazyc2_url, lazyc2_key)"}, {"kind": "function", "line": 389, "name": "run_scenario", "signature": "def run_scenario(scenario, outroot, tasking_mode, key, sign_key, profiles, c_modes, capture, lazyc2_url, lazyc2_key)"}, {"kind": "function", "line": 434, "name": "latest_run", "signature": "def latest_run(scenario_id, artifacts_root)"}, {"kind": "function", "line": 442, "name": "manifests_in", "signature": "def manifests_in(run_dir)"}, {"kind": "function", "line": 68, "name": "parse_block", "signature": "def parse_block(i, indent)"}]}, {"doc": "WWT1 tasking frame: LZSS (Okumura EI=11/EJ=4), AES-256-CFB, or both.", "id": "ww/tasking.py", "kind": "module", "label": "tasking.py", "language": "py", "sha256": "0c7c98b4d415caa9", "symbol_count": 14, "symbols": [{"kind": "class", "line": 30, "name": "_BitWriter", "signature": "class _BitWriter"}, {"kind": "class", "line": 52, "name": "_BitReader", "signature": "class _BitReader"}, {"kind": "function", "line": 75, "name": "lzss_encode", "signature": "def lzss_encode(data)"}, {"kind": "function", "line": 133, "name": "lzss_decode", "signature": "def lzss_decode(data, outlen)"}, {"kind": "function", "line": 168, "name": "_cfb", "signature": "def _cfb()"}, {"kind": "function", "line": 176, "name": "_aes_cfb_encrypt", "signature": "def _aes_cfb_encrypt(plain, key, iv)"}, {"kind": "function", "line": 183, "name": "_aes_cfb_decrypt", "signature": "def _aes_cfb_decrypt(cipher, key, iv)"}, {"kind": "function", "line": 190, "name": "pack", "signature": "def pack(data, mode, key)"}, {"kind": "function", "line": 208, "name": "unpack", "signature": "def unpack(frame, key)"}, {"kind": "method", "line": 31, "name": "__init__", "signature": "def __init__(self)"}, {"kind": "method", "line": 36, "name": "bit", "signature": "def bit(self, one)"}, {"kind": "method", "line": 45, "name": "flush", "signature": "def flush(self)"}, {"kind": "method", "line": 53, "name": "__init__", "signature": "def __init__(self, data)"}, {"kind": "method", "line": 59, "name": "bits", "signature": "def bits(self, n)"}]}, {"doc": "Rule pack validation: YARA, Sigma (subset), Suricata content, plus engine skips.", "id": "ww/validate.py", "kind": "module", "label": "validate.py", "language": "py", "sha256": "04304f63b4cfcf12", "symbol_count": 21, "symbols": [{"kind": "class", "line": 19, "name": "RuleResult", "signature": "class RuleResult"}, {"kind": "class", "line": 33, "name": "Report", "signature": "class Report"}, {"kind": "function", "line": 88, "name": "_load_manifests", "signature": "def _load_manifests(run_dir, scenario_id)"}, {"kind": "function", "line": 101, "name": "_expected", "signature": "def _expected(man, engine, rule)"}, {"kind": "function", "line": 105, "name": "validate_yara", "signature": "def validate_yara(manifests, report, rules_dir)"}, {"kind": "function", "line": 180, "name": "_event_matches", "signature": "def _event_matches(ev, selection)"}, {"kind": "function", "line": 209, "name": "_normalized_events", "signature": "def _normalized_events(man)"}, {"kind": "function", "line": 245, "name": "validate_sigma", "signature": "def validate_sigma(manifests, report, rules_dir)"}, {"kind": "function", "line": 284, "name": "_suricata_content", "signature": "def _suricata_content(rule_text)"}, {"kind": "function", "line": 307, "name": "validate_suricata", "signature": "def validate_suricata(manifests, report, rules_dir)"}, {"kind": "function", "line": 352, "name": "validate_other", "signature": "def validate_other(manifests, report, rules_dir)"}, {"kind": "function", "line": 379, "name": "validate_canary_contract", "signature": "def validate_canary_contract(manifests, report)"}, {"doc": "Cross-check hand-authored expected_detections against measured signals.", "kind": "function", "line": 412, "name": "validate_expectations", "signature": "def validate_expectations(manifests, report)"}, {"kind": "function", "line": 442, "name": "validate_pack", "signature": "def validate_pack(manifests, report)"}, {"kind": "function", "line": 458, "name": "validate_schema", "signature": "def validate_schema(manifests, report)"}, {"kind": "function", "line": 475, "name": "run_validation", "signature": "def run_validation(run_dir, scenario_id, rules_dir)"}, {"kind": "method", "line": 28, "name": "as_dict", "signature": "def as_dict(self)"}, {"kind": "method", "line": 36, "name": "add", "signature": "def add(self, r)"}, {"kind": "method", "line": 39, "name": "summary", "signature": "def summary(self)"}, {"kind": "method", "line": 65, "name": "failed", "signature": "def failed(self)"}, {"kind": "method", "line": 68, "name": "to_markdown", "signature": "def to_markdown(self)"}]}], "type": "CodePropertyGraph", "version": "1.0"}
```

---

## Architecture Reference

### C (16 files)

#### `ww_beacon.c`
**Path:** `core/ww_beacon.c`

**Functions:**
- `on_signal` (line 77) `static void on_signal(int sig)`
- `now_ms` (line 83) `static unsigned long long now_ms(void)`
- `sleep_jitter` (line 90) `static void sleep_jitter(void)`
- `xor_apply` (line 103) `static void xor_apply(uint8_t *buf, size_t len)`
- `c2_poll` (line 110) `static int c2_poll(char **cmd_out)`
- `local_ips` (line 150) `static char *local_ips(void)`
- `c2_report` (line 178) `static int c2_report(const char *command, const char *output, const char *status)`
- `out_printf` (line 247) `static void out_printf(struct outbuf *o, const char *fmt, ...)`
- `compile_source` (line 266) `static int compile_source(const uint8_t *src, size_t len, uint8_t **cvm_out, size_t *cvm_len)`
- `op_execute` (line 281) `static int op_execute(const uint8_t *src, size_t len, struct outbuf *o)`
- `op_load` (line 309) `static int op_load(const char *slot, const uint8_t *src, size_t len, struct outbuf *o)`
- `capture_output` (line 330) `static void capture_output(FILE *cap, struct outbuf *o)`
- `op_bof` (line 344) `static int op_bof(const uint8_t *data, size_t len, struct outbuf *o)`
- `op_elf` (line 396) `static int op_elf(const uint8_t *data, size_t len, struct outbuf *o)`
- `setting_get` (line 438) `static const char *setting_get(const char *key)`
- `setting_set` (line 446) `static void setting_set(const char *key, const char *value)`
- `c2_add` (line 460) `static int c2_add(const char *url)`
- `dispatch` (line 469) `static int dispatch(const char *cmd, struct outbuf *o)`
- `usage` (line 651) `static void usage(const char *argv0)`
- `main` (line 660) `int main(int argc, char **argv)`

**Macros:**
- `_GNU_SOURCE` (line 12) `#define _GNU_SOURCE`
- `WW_MAX_C2` (line 41) `#define WW_MAX_C2`
- `WW_MAX_SETTINGS` (line 42) `#define WW_MAX_SETTINGS`
- `WW_OUT_MAX` (line 43) `#define WW_OUT_MAX`

**Structs:**
- `c2_entry` (line 45)
- `ww_settings` (line 49)
- `outbuf` (line 241)

#### `ww_crypto.c`
**Path:** `core/ww_crypto.c`

**Functions:**
- `hexval` (line 17) `static int hexval(int c)`
- `ww_hex_decode` (line 28) `uint8_t *ww_hex_decode(const char *hex, size_t *out_len)`
- `ww_b64_encode` (line 49) `char *ww_b64_encode(const uint8_t *in, size_t len)`
- `ww_b64_decode` (line 65) `uint8_t *ww_b64_decode(const char *in, size_t *out_len)`
- `ww_xor_apply` (line 91) `void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen)`
- `ww_key_load` (line 99) `int ww_key_load(const char *path, uint8_t key[32])`
- `ww_envelope_encrypt` (line 142) `char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len)`
- `ww_envelope_decrypt` (line 167) `uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len)`
- `ww_hmac_sha256_hex` (line 186) `int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out,
             ...`
- `json_string` (line 202) `static int json_string(const char *json, const char *key, char *out, size_t outlen)`
- `aes_gcm_decrypt` (line 230) `static int aes_gcm_decrypt(const uint8_t key[32], const uint8_t *data, size_t len,
              ...`
- `ww_rat_key_resolve` (line 266) `int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen)`
- `ww_json_escape` (line 320) `void ww_json_escape(const char *in, char *out, size_t outlen)`

**Macros:**
- `_GNU_SOURCE` (line 2) `#define _GNU_SOURCE`

#### `ww_host.c`
**Path:** `core/ww_host.c`

**Functions:**
- `hexval` (line 18) `static int hexval(int c)`
- `hex_decode` (line 29) `static uint8_t *hex_decode(const char *hex, size_t *out_len)`
- `cmd_load` (line 50) `static void cmd_load(char *args)`
- `cmd_call` (line 85) `static void cmd_call(char *args)`
- `cmd_jit` (line 107) `static void cmd_jit(char *args)`
- `main` (line 124) `int main(void)`

**Macros:**
- `_GNU_SOURCE` (line 2) `#define _GNU_SOURCE`

#### `ww_http.c`
**Path:** `core/ww_http.c`

**Functions:**
- `parse_url` (line 25) `static int parse_url(const char *u, struct url *out)`
- `tcp_connect` (line 76) `static int tcp_connect(const char *host, const char *port)`
- `io_write` (line 98) `static int io_write(SSL *ssl, int fd, const uint8_t *buf, size_t len)`
- `io_read` (line 112) `static ssize_t io_read(SSL *ssl, int fd, uint8_t *buf, size_t len)`
- `ww_http_request` (line 119) `int ww_http_request(const char *url_str, const char *method, const uint8_t *body,
               ...`

**Macros:**
- `_GNU_SOURCE` (line 2) `#define _GNU_SOURCE`

**Structs:**
- `url` (line 18)

#### `ww_io.c`
**Path:** `core/ww_io.c`

**Functions:**
- `ww_memfd_new` (line 14) `int ww_memfd_new(const char *name)`
- `ww_write_all` (line 19) `int ww_write_all(int fd, const void *buf, size_t len)`
- `ww_read_fd_all` (line 35) `uint8_t *ww_read_fd_all(int fd, size_t *out_len)`
- `ww_read_file` (line 73) `uint8_t *ww_read_file(const char *path, size_t *out_len)`

**Macros:**
- `_GNU_SOURCE` (line 2) `#define _GNU_SOURCE`

#### `ww_launch.c`
**Path:** `core/ww_launch.c`

**Functions:**
- `ww_execveat` (line 39) `static int ww_execveat(int dirfd, const char *path, char *const argv[], char *const envp[],
     ...` - *if defined(__GLIBC__) && (__GLIBC__ < 2 || (__GLIBC__ == 2 && __GLIBC_MINOR__ < 34))*
- `now_ns` (line 75) `static uint64_t now_ns(void)`
- `ev` (line 82) `static void ev(const char *fmt, ...)`
- `jesc` (line 96) `static const char *jesc(const char *s)`
- `die` (line 143) `static void die(const char *msg)`
- `memfd_new` (line 149) `static int memfd_new(const char *name)`
- `write_all` (line 157) `static void write_all(int fd, const void *buf, size_t len)`
- `read_fd_all` (line 172) `static uint8_t *read_fd_all(int fd, size_t *out_len)`
- `read_file` (line 205) `static uint8_t *read_file(const char *path, size_t *out_len)`
- `load_key` (line 216) `static int load_key(const char *path, uint8_t key[32])`
- `canary_seg` (line 260) `static int canary_seg(const char **p)`
- `canary_contract_ok` (line 268) `static int canary_contract_ok(const char *t)`
- `find_canary` (line 283) `static void find_canary(const uint8_t *src, size_t len)`
- `wait_child` (line 311) `static int wait_child(pid_t pid, int *status)`
- `run_tool` (line 322) `static int run_tool(char *const argv[], int stdout_fd, const char *stage)`
- `backed_kind` (line 343) `static const char *backed_kind(const char *path)`
- `seen_region` (line 360) `static int seen_region(struct seen *s, int *n, uintptr_t addr, const char *perms,
               ...`
- `seen_magic` (line 378) `static int seen_magic(struct seen *s, int *n, uintptr_t addr, int kind)`
- `scan_should` (line 392) `static int scan_should(struct seen *s, int *n, uintptr_t addr, int *done, size_t budget)`
- `scan_mark_done` (line 415) `static void scan_mark_done(struct seen *s, int n, uintptr_t addr)`
- `memmem_find` (line 424) `static long memmem_find(const uint8_t *hay, size_t hlen, const uint8_t *needle, size_t nlen)`
- `dump_mem` (line 435) `static void dump_mem(const char *tag, pid_t pid, uintptr_t addr, const uint8_t *buf, size_t len,
...`
- `scan_region` (line 457) `static void scan_region(int memfd, pid_t pid, uintptr_t start, size_t len, const char *perms,
   ...`
- `proc_alive` (line 519) `static int proc_alive(pid_t pid)`
- `sample_child` (line 540) `static int sample_child(pid_t pid, int expect_exec)`
- `wipe_canary` (line 632) `static void wipe_canary(void)`
- `run_bof` (line 640) `static int run_bof(const struct opts *o)`
- `spawn_profile` (line 717) `static int spawn_profile(const struct opts *o, int cvm_fd, int elf_fd, pid_t *pid_out)`
- `run_sample` (line 773) `static int run_sample(const struct opts *o)`
- `run_profile` (line 803) `static int run_profile(const struct opts *o, int cvm_fd, int elf_fd)`
- `dump_artifact` (line 848) `static void dump_artifact(const char *dir, const char *name, int fd)`
- `env_or` (line 871) `static const char *env_or(const char *v, const char *name)`
- `usage` (line 878) `static void usage(const char *argv0)`
- `main` (line 891) `int main(int argc, char **argv)`

**Macros:**
- `_GNU_SOURCE` (line 2) `#define _GNU_SOURCE`
- `MAX_SEEN` (line 27) `#define MAX_SEEN`
- `SAMPLE_SLEEP_US` (line 28) `#define SAMPLE_SLEEP_US`
- `GATE_SAMPLES` (line 29) `#define GATE_SAMPLES`
- `GATE_MAX_ROUNDS` (line 30) `#define GATE_MAX_ROUNDS`
- `SAMPLE_BYTE_CAP` (line 31) `#define SAMPLE_BYTE_CAP`
- `SCAN_WINDOW` (line 32) `#define SCAN_WINDOW`
- `SCAN_WINDOWS` (line 33) `#define SCAN_WINDOWS`
- `SCAN_TRIES` (line 34) `#define SCAN_TRIES`
- `CANARY_PREFIX` (line 35) `#define CANARY_PREFIX`
- `CANARY_MAX` (line 36) `#define CANARY_MAX`
- `ww_execveat` (line 45) `#define ww_execveat`

**Structs:**
- `opts` (line 48)
- `seen` (line 352)

#### `ww_loader.c`
**Path:** `core/ww_loader.c`

**Functions:**
- `ww_now_ns` (line 20) `static unsigned long ww_now_ns(void)`
- `range_ok` (line 27) `static int range_ok(size_t off, size_t size, size_t len)`
- `read_fd_all` (line 32) `static uint8_t *read_fd_all(int fd, size_t *out_len)`
- `ww_print` (line 66) `static void ww_print(const char *s, int len)`
- `ww_read` (line 80) `static int ww_read(char *buf, int len)`
- `ww_exit` (line 85) `static void ww_exit(int code)`
- `ww_now_ns_export` (line 90) `static unsigned long ww_now_ns_export(void)`
- `ww_bof_sym_lookup` (line 108) `static uintptr_t ww_bof_sym_lookup(const char *name)`
- `ww_bof_release` (line 116) `void ww_bof_release(struct ww_bof_ctx *ctx)`
- `ww_bof_load` (line 128) `int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx)`
- `ww_bof_load_file` (line 354) `int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx)`
- `ww_bof_invoke` (line 370) `int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv)`
- `ww_elf_set_error` (line 379) `static void ww_elf_set_error(const char *why)`
- `ww_elf_last_error` (line 384) `const char *ww_elf_last_error(void)`
- `ww_elf_load` (line 391) `int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out)`

**Macros:**
- `_GNU_SOURCE` (line 2) `#define _GNU_SOURCE`
- `ELF_FAIL` (line 389) `#define ELF_FAIL(why)`

**Structs:**
- `ww_bof_sym` (line 95)

#### `ww_lzss.c`
**Path:** `core/ww_lzss.c`

**Functions:**
- `bw_bit` (line 20) `static void bw_bit(bitw *w, int one)`
- `bw_flush` (line 35) `static void bw_flush(bitw *w)`
- `ww_lzss_encode` (line 47) `size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)`
- `br_bit` (line 122) `static int br_bit(bitr *r, int n)`
- `ww_lzss_scrub` (line 142) `void ww_lzss_scrub(void)`
- `ww_lzss_decode` (line 147) `size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)`

**Macros:**
- `EI` (line 5) `#define EI`
- `EJ` (line 6) `#define EJ`
- `P` (line 7) `#define P`
- `N` (line 8) `#define N`
- `F` (line 9) `#define F`

**Structs:**
- `bitw` (line 11)
- `bitr` (line 114)

#### `ww_pipeline.c`
**Path:** `core/ww_pipeline.c`

**Functions:**
- `wait_child` (line 17) `static int wait_child(pid_t pid, int *status)`
- `run_tool` (line 28) `static int run_tool(char *const argv[], int stdout_fd)`
- `run_ld` (line 47) `static int run_ld(const char *ld, const char *fmt, int in_fd, int out_fd)`
- `ww_pipeline_compile` (line 64) `int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc,
                 ...`
- `ww_compile_free` (line 116) `void ww_compile_free(struct ww_compile *c)`

**Macros:**
- `_GNU_SOURCE` (line 2) `#define _GNU_SOURCE`

#### `ww_slot.c`
**Path:** `core/ww_slot.c`

**Functions:**
- `func_name` (line 14) `static const char *func_name(CvmState *vm, uint32_t idx)`
- `resolve_func` (line 25) `static int resolve_func(CvmState *vm, const char *name, uint32_t *out)`
- `data_r64` (line 46) `static uint64_t data_r64(CvmState *vm, size_t off)`
- `data_w64` (line 54) `static void data_w64(CvmState *vm, size_t off, uint64_t v)`
- `ensure_guest_stack` (line 60) `static void ensure_guest_stack(CvmState *vm)`
- `reset_frames` (line 82) `static void reset_frames(CvmState *vm)`
- `call_func` (line 91) `static int call_func(CvmState *vm, uint32_t idx, int argc, uint64_t *args, int64_t *ret)`
- `ww_slot_find` (line 128) `struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name)`
- `free_slot` (line 136) `static struct ww_slot *free_slot(struct ww_slot *slots, int max)`
- `ww_slot_load` (line 144) `int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data,
         ...`
- `ww_slot_call` (line 172) `int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc,
  ...`
- `ww_slot_drop` (line 219) `int ww_slot_drop(struct ww_slot *slots, int max, const char *name)`
- `ww_slot_destroy_all` (line 229) `void ww_slot_destroy_all(struct ww_slot *slots, int max)`
- `ww_slot_list` (line 238) `int ww_slot_list(struct ww_slot *slots, int max, FILE *out)`

**Macros:**
- `_GNU_SOURCE` (line 2) `#define _GNU_SOURCE`

#### `ww_tasking.c`
**Path:** `core/ww_tasking.c`

**Functions:**
- `rd32` (line 10) `static uint32_t rd32(const uint8_t *p)`
- `wr32` (line 15) `static void wr32(uint8_t *p, uint32_t v)`
- `ww_tasking_unpack` (line 23) `ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key,
                ...`
- `ww_tasking_pack` (line 80) `size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key,
       ...`

#### `payload.c`
**Path:** `scenarios/S01_compile_on_victim/payload.c`

**Functions:**
- `main` (line 4) `int main(void)`

#### `payload.c`
**Path:** `scenarios/S02_encrypted_tasking/payload.c`

**Functions:**
- `main` (line 4) `int main(void)`

#### `payload.c`
**Path:** `scenarios/_template/payload.c`

**Functions:**
- `main` (line 4) `int main(void)`

#### `ww_mock_c2.c`
**Path:** `tools/ww_mock_c2.c`

**Functions:**
- `key_from_spec` (line 24) `static int key_from_spec(const char *spec, uint8_t key[32])`
- `read_request` (line 39) `static int read_request(int fd, char *method, size_t mlen, char *path, size_t plen,
             ...`
- `respond` (line 99) `static void respond(int fd, int code, const char *body, size_t blen)`
- `main` (line 110) `int main(int argc, char **argv)`

**Macros:**
- `_GNU_SOURCE` (line 2) `#define _GNU_SOURCE`
- `MAX_COMMANDS` (line 16) `#define MAX_COMMANDS`

#### `ww_morph.c`
**Path:** `tools/ww_morph.c`

**Functions:**
- `hexval` (line 4) `static int hexval(int c)`
- `main` (line 15) `int main(int argc, char **argv)`

### H (8 files)

#### `ww_crypto.h`
**Path:** `core/ww_crypto.h`

**Functions:**
- `ww_hex_decode` (line 7) `uint8_t *ww_hex_decode(const char *hex, size_t *out_len);`
- `ww_b64_encode` (line 8) `char *ww_b64_encode(const uint8_t *in, size_t len);`
- `ww_b64_decode` (line 9) `uint8_t *ww_b64_decode(const char *in, size_t *out_len);`
- `ww_xor_apply` (line 10) `void ww_xor_apply(uint8_t *buf, size_t len, const uint8_t *key, size_t keylen);`
- `ww_key_load` (line 11) `int ww_key_load(const char *path, uint8_t key[32]);`
- `ww_envelope_encrypt` (line 12) `char *ww_envelope_encrypt(const uint8_t key[32], const uint8_t *plain, size_t len);`
- `ww_envelope_decrypt` (line 13) `uint8_t *ww_envelope_decrypt(const uint8_t key[32], const char *b64, size_t *out_len);`
- `ww_hmac_sha256_hex` (line 14) `int ww_hmac_sha256_hex(const char *key, const uint8_t *data, size_t len, char *out, size_t outlen);`
- `ww_json_escape` (line 16) `void ww_json_escape(const char *in, char *out, size_t outlen);`
- `ww_rat_key_resolve` (line 17) `int ww_rat_key_resolve(const char *spec, const char *aes_key_file, char *out, size_t outlen);`

**Macros:**
- `WW_CRYPTO_H` (line 2) `#define WW_CRYPTO_H`

#### `ww_http.h`
**Path:** `core/ww_http.h`

**Functions:**
- `ww_http_request` (line 13) `int ww_http_request(const char *url, const char *method, const uint8_t *body, size_t blen, const char *rat_key, int verify_tls, struct ww_http_resp *out);`

**Macros:**
- `WW_HTTP_H` (line 2) `#define WW_HTTP_H`

**Structs:**
- `ww_http_resp` (line 7)

#### `ww_io.h`
**Path:** `core/ww_io.h`

**Functions:**
- `ww_memfd_new` (line 7) `int ww_memfd_new(const char *name);`
- `ww_write_all` (line 8) `int ww_write_all(int fd, const void *buf, size_t len);`
- `ww_read_fd_all` (line 9) `uint8_t *ww_read_fd_all(int fd, size_t *out_len);`
- `ww_read_file` (line 10) `uint8_t *ww_read_file(const char *path, size_t *out_len);`

**Macros:**
- `WW_IO_H` (line 2) `#define WW_IO_H`

#### `ww_loader.h`
**Path:** `core/ww_loader.h`

**Functions:**
- `ww_bof_release` (line 16) `void ww_bof_release(struct ww_bof_ctx *ctx);`
- `ww_bof_load` (line 17) `int ww_bof_load(uint8_t *img, size_t len, struct ww_bof_ctx *ctx);`
- `ww_bof_load_file` (line 18) `int ww_bof_load_file(const char *path, struct ww_bof_ctx *ctx);`
- `ww_bof_invoke` (line 19) `int ww_bof_invoke(struct ww_bof_ctx *ctx, int argc, char **argv);`
- `ww_elf_load` (line 21) `int ww_elf_load(int fd, uintptr_t *entry_out, uintptr_t *sp_out);`
- `ww_elf_last_error` (line 22) `const char *ww_elf_last_error(void);`
- `ww_elf_jump` (line 23) `void ww_elf_jump(uintptr_t entry, uintptr_t sp) __attribute__((noreturn));`

**Macros:**
- `WW_LOADER_H` (line 2) `#define WW_LOADER_H`

**Structs:**
- `ww_bof_ctx` (line 7)

#### `ww_lzss.h`
**Path:** `core/ww_lzss.h`

**Functions:**
- `ww_lzss_encode` (line 7) `size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);`
- `ww_lzss_decode` (line 8) `size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap);`
- `ww_lzss_scrub` (line 9) `void ww_lzss_scrub(void);`

**Macros:**
- `WW_LZSS_H` (line 2) `#define WW_LZSS_H`

#### `ww_pipeline.h`
**Path:** `core/ww_pipeline.h`

**Functions:**
- `ww_pipeline_compile` (line 18) `int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc, const char *ld, struct ww_compile *out);`
- `ww_compile_free` (line 20) `void ww_compile_free(struct ww_compile *c);`

**Macros:**
- `WW_PIPELINE_H` (line 2) `#define WW_PIPELINE_H`

**Structs:**
- `ww_compile` (line 7)

#### `ww_slot.h`
**Path:** `core/ww_slot.h`

**Functions:**
- `ww_slot_find` (line 18) `struct ww_slot *ww_slot_find(struct ww_slot *slots, int max, const char *name);`
- `ww_slot_load` (line 19) `int ww_slot_load(struct ww_slot *slots, int max, const char *name, const uint8_t *data, size_t len, char *err, size_t errlen);`
- `ww_slot_call` (line 21) `int ww_slot_call(struct ww_slot *slots, int max, const char *name, const char *func, int argc, uint64_t *args, int64_t *ret, char *err, size_t errlen);`
- `ww_slot_drop` (line 23) `int ww_slot_drop(struct ww_slot *slots, int max, const char *name);`
- `ww_slot_destroy_all` (line 24) `void ww_slot_destroy_all(struct ww_slot *slots, int max);`
- `ww_slot_list` (line 25) `int ww_slot_list(struct ww_slot *slots, int max, FILE *out);`

**Macros:**
- `WW_SLOT_H` (line 2) `#define WW_SLOT_H`
- `WW_MAX_SLOTS` (line 10) `#define WW_MAX_SLOTS`

**Structs:**
- `ww_slot` (line 12)

#### `ww_tasking.h`
**Path:** `core/ww_tasking.h`

**Functions:**
- `ww_tasking_unpack` (line 18) `ssize_t ww_tasking_unpack(const uint8_t *frame, size_t flen, const uint8_t *key, uint8_t *out, size_t outcap);`
- `ww_tasking_pack` (line 20) `size_t ww_tasking_pack(uint8_t mode, const uint8_t *in, size_t inlen, const uint8_t *key, uint8_t *out, size_t outcap);`

**Macros:**
- `WW_TASKING_H` (line 2) `#define WW_TASKING_H`
- `WW_TASKING_MAGIC` (line 8) `#define WW_TASKING_MAGIC`
- `WW_TASKING_HDR` (line 9) `#define WW_TASKING_HDR`
- `WW_TASKING_VERSION` (line 10) `#define WW_TASKING_VERSION`

### PY (32 files)

#### `app.py`
**Path:** `app.py`
**File Doc:** *app.py  Autor: Gris Iscomeback Correo electrónico: grisiscomeback[at]gmail[dot]com Fecha de creación: xx/xx/xxxx Licencia: GPL v3  Descripción:*

*No symbols extracted*

#### `canary.py`
**Path:** `oracle/canary.py`
**File Doc:** *Canary contract helpers. Frozen in P0: see CONTRACT.md.*

**Functions:**
- `new_canary` (line 13) `def new_canary(scenario, profile, nonce)` - *Build one canary token: WW-CANARY-<scenario>-<profile>-<nonce8>.*
- `extract` (line 19) `def extract(text)` - *Return every canary-looking token in text, deduplicated, in order.*
- `validate` (line 29) `def validate(token)` - *Check the frozen contract shape (uppercase scenario/profile, hex nonce).*

#### `ww_cvm_scan.py`
**Path:** `rules/volatility/ww_cvm_scan.py`
**File Doc:** *Volatility 3 plugin: scan process memory for CVM v2 modules (magic CVM\\x04).  Usage (once volatility3 is installed): vol -f dump.lime -r ww.rules --plugin-dirs rules/volatility wwcvmscan*

**Classes:**
- `WWCvmScan` (line 20) `class WWCvmScan(PluginInterface)` - *Scan process address spaces for CVM v2 module magic.*

**Methods:**
- `get_requirements` (line 27) `def get_requirements(cls)`
- `_scan_process` (line 39) `def _scan_process(self, proc)`
- `_generator` (line 54) `def _generator(self)`
- `run` (line 66) `def run(self)`

#### `component.py`
**Path:** `scenarios/S09_frosty_bridge/component.py`
**File Doc:** *One FrostyStash-style component: net, bridge or system.  The three roles mimic the decomposition of the report: a network component, a bridge that relays through a local SQLite bus, and a system component that does the local work. IPC is a unix socket (the Linux analogue of the Windows Messages the Windows tools use), and every log line carries a GUID plus a morph-encoded copy of the payload (XOR keyed by the GUID).*

**Functions:**
- `morph` (line 25) `def morph(text, guid)`
- `jline` (line 30) `def jline()`
- `_recv` (line 34) `def _recv(conn)`
- `main` (line 46) `def main(role, name, guid)`
- `note` (line 53) `def note(kind, payload)`

#### `driver.py`
**Path:** `scenarios/S09_frosty_bridge/driver.py`
**File Doc:** *FrostyStash-style decomposition driver: net + bridge + system over SQLite.*

*No symbols extracted*

#### `driver.py`
**Path:** `scenarios/S10_benign_jit/driver.py`
**File Doc:** *Benign JIT-like workload for the negative corpus (profile N).  A real JIT runtime (browser, JVM, .NET) creates writable-executable code pages and churns its heap. This driver does the same with no malicious intent, so rules that fire on it are measuring false positives, not detection.*

*No symbols extracted*

#### `bdd.py`
**Path:** `tests/bdd.py`
**File Doc:** *Minimal stdlib BDD runner: Gherkin features + regex step registry.  No external framework: the repo is stdlib-first (see CLAUDE.md).*

**Functions:**
- `step` (line 26) `def step(pattern)`
- `find_step` (line 34) `def find_step(text)`
- `_payload` (line 45) `def _payload(n)`
- `_pack` (line 51) `def _pack(mode)`
- `_pack_nokey` (line 56) `def _pack_nokey(mode)`
- `_unpack_same` (line 65) `def _unpack_same()`
- `_pack_failed` (line 70) `def _pack_failed()`
- `_valid_frame` (line 76) `def _valid_frame()`
- `_truncate` (line 81) `def _truncate(n)`
- `_unpack_fails` (line 86) `def _unpack_fails()`
- `_gen_canary` (line 95) `def _gen_canary(scenario, profile)`
- `_canary_ok` (line 100) `def _canary_ok()`
- `_candidate` (line 105) `def _candidate(value)`
- `_canary_rejected` (line 110) `def _canary_rejected()`
- `_toolchain` (line 115) `def _toolchain()`
- `_core` (line 121) `def _core()`
- `_unknown_opt` (line 127) `def _unknown_opt()`
- `run_feature` (line 139) `def run_feature(path)`
- `main` (line 187) `def main()`
- `deco` (line 27) `def deco(fn)`
- `flush` (line 145) `def flush()`

#### `mutation.py`
**Path:** `tests/mutation.py`
**File Doc:** *Mutation testing: a mutant that survives means the tests are weak.  Each mutant mutates one source file, runs a focused test command and expects the command to FAIL. Surviving mutants make this script exit 1.*

**Functions:**
- `clear_pycache` (line 70) `def clear_pycache()`
- `run` (line 78) `def run(cmd)`
- `main` (line 84) `def main()`

#### `spec_check.py`
**Path:** `tests/spec_check.py`
**File Doc:** *SDD checks: the specs in docs/ and the schema must match the implementation.*

**Functions:**
- `check` (line 20) `def check(name, cond, detail)`
- `main` (line 26) `def main()`

#### `t_ww.py`
**Path:** `tests/t_ww.py`
**File Doc:** *T1-T6 regression harness for the oracle truth layer.  Uses a fake toolchain (minigcc/ld/cvm) so it exercises ww_launch's event handling, not the real compiler. Run: python3 tests/t_ww.py*

**Classes:**
- `Harness` (line 117) `class Harness`

**Functions:**
- `write_exe` (line 75) `def write_exe(path, text)`
- `build_fixtures` (line 80) `def build_fixtures(work)`
- `main` (line 303) `def main()`

**Methods:**
- `__init__` (line 118) `def __init__(self)`
- `cleanup` (line 123) `def cleanup(self)`
- `run` (line 126) `def run(self, tag, profile, c_mode, source, cvm, fake_cvm, bof)`
- `check` (line 173) `def check(self, name, cond, detail)`
- `t1_gate_lost` (line 176) `def t1_gate_lost(self)`
- `t2_regions` (line 185) `def t2_regions(self)`
- `t3_json_escape` (line 190) `def t3_json_escape(self)`
- `t4_et_exec_reflect` (line 203) `def t4_et_exec_reflect(self)`
- `t5_rw_to_rx` (line 214) `def t5_rw_to_rx(self)`
- `t6_canary_scan` (line 223) `def t6_canary_scan(self)`
- `t7_bof_gate_phase` (line 233) `def t7_bof_gate_phase(self)`
- `t8_bof_data_write` (line 246) `def t8_bof_data_write(self)`
- `t9_canary_contract` (line 255) `def t9_canary_contract(self)`
- `t10_sample_mode` (line 269) `def t10_sample_mode(self)`
- `report` (line 294) `def report(self)`

#### `test_c_beacon.py`
**Path:** `tests/test_c_beacon.py`

**Classes:**
- `CBeaconTests` (line 15) `class CBeaconTests(TestCase)`

**Methods:**
- `setUp` (line 16) `def setUp(self)`
- `_run` (line 26) `def _run(self, command, extra)`
- `test_id_roundtrip` (line 52) `def test_id_roundtrip(self)`
- `test_execute_compiles_in_memory` (line 59) `def test_execute_compiles_in_memory(self)`
- `test_module_resident_across_commands` (line 72) `def test_module_resident_across_commands(self)`

#### `test_canary.py`
**Path:** `tests/test_canary.py`

**Classes:**
- `CanaryTests` (line 12) `class CanaryTests(TestCase)`

**Methods:**
- `test_contract_shape` (line 13) `def test_contract_shape(self)`
- `test_rejects_non_contract` (line 18) `def test_rejects_non_contract(self)`
- `test_extract` (line 22) `def test_extract(self)`
- `test_unique_nonce` (line 27) `def test_unique_nonce(self)`
- `test_extra_segment_rejected` (line 32) `def test_extra_segment_rejected(self)`
- `test_c_and_python_agree` (line 35) `def test_c_and_python_agree(self)`

#### `test_collector.py`
**Path:** `tests/test_collector.py`

**Classes:**
- `CollectorTests` (line 20) `class CollectorTests(TestCase)`

**Methods:**
- `test_parse_strace_events` (line 21) `def test_parse_strace_events(self)`
- `test_openat_outside_run_dir_is_ignored` (line 35) `def test_openat_outside_run_dir_is_ignored(self)`
- `test_backed_from_fd` (line 40) `def test_backed_from_fd(self)`

#### `test_host.py`
**Path:** `tests/test_host.py`

**Classes:**
- `ResidentModuleTests` (line 26) `class ResidentModuleTests(TestCase)`

**Methods:**
- `test_compile_from_wwt1_and_resident_state` (line 27) `def test_compile_from_wwt1_and_resident_state(self)`

#### `test_lazyc2_link.py`
**Path:** `tests/test_lazyc2_link.py`

**Classes:**
- `LazyC2LinkTests` (line 13) `class LazyC2LinkTests(TestCase)`
- `MockLazyC2ServerTests` (line 48) `class MockLazyC2ServerTests(TestCase)`
- `Handler` (line 57) `class Handler(BaseHTTPRequestHandler)`

**Methods:**
- `test_envelope_roundtrip` (line 14) `def test_envelope_roundtrip(self)`
- `test_envelope_matches_lazyc2_wire_format` (line 20) `def test_envelope_matches_lazyc2_wire_format(self)`
- `test_key_loading` (line 36) `def test_key_loading(self)`
- `test_report_reaches_lazyc2_wire_protocol` (line 49) `def test_report_reaches_lazyc2_wire_protocol(self)`
- `do_POST` (line 58) `def do_POST(self)`
- `log_message` (line 66) `def log_message(self)`

#### `test_manifest.py`
**Path:** `tests/test_manifest.py`

**Classes:**
- `ManifestTests` (line 25) `class ManifestTests(TestCase)`

**Methods:**
- `test_minimal_manifest_valid` (line 26) `def test_minimal_manifest_valid(self)`
- `test_rejects_bad_profile` (line 29) `def test_rejects_bad_profile(self)`
- `test_rejects_missing_fields` (line 33) `def test_rejects_missing_fields(self)`
- `test_merkle_root_is_order_independent` (line 37) `def test_merkle_root_is_order_independent(self)`
- `test_pack_binding_detects_tamper` (line 42) `def test_pack_binding_detects_tamper(self)`
- `test_sign_verify_when_available` (line 59) `def test_sign_verify_when_available(self)`

#### `test_native_beacon.py`
**Path:** `tests/test_native_beacon.py`
**File Doc:** *Native C beacon end-to-end against the C mock lazyc2 server.*

**Classes:**
- `NativeBeaconTests` (line 36) `class NativeBeaconTests(TestCase)`

**Functions:**
- `_free_port` (line 15) `def _free_port()`
- `_server` (line 21) `def _server(port, key_hex)`

**Methods:**
- `setUp` (line 37) `def setUp(self)`
- `_beacon` (line 44) `def _beacon(self, port)`
- `test_exit_command_reports_to_mock` (line 63) `def test_exit_command_reports_to_mock(self)`
- `test_unknown_command_is_rejected` (line 76) `def test_unknown_command_is_rejected(self)`
- `test_hmac_signed_poll` (line 87) `def test_hmac_signed_poll(self)`
- `test_wrong_rat_key_is_visible` (line 97) `def test_wrong_rat_key_is_visible(self)`
- `test_remote_payload_staged_in_memfd` (line 107) `def test_remote_payload_staged_in_memfd(self)`

#### `test_report.py`
**Path:** `tests/test_report.py`

**Classes:**
- `ReportTests` (line 26) `class ReportTests(TestCase)`

**Methods:**
- `test_signals` (line 27) `def test_signals(self)`
- `test_matrix_markdown` (line 37) `def test_matrix_markdown(self)`

#### `test_rules.py`
**Path:** `tests/test_rules.py`

**Classes:**
- `RulePackTests` (line 12) `class RulePackTests(TestCase)`

**Methods:**
- `test_suricata_rules_have_real_magic` (line 13) `def test_suricata_rules_have_real_magic(self)`
- `test_sigma_yaml_parses` (line 18) `def test_sigma_yaml_parses(self)`
- `test_yara_compiles` (line 30) `def test_yara_compiles(self)`
- `test_volatility_plugin_compiles` (line 38) `def test_volatility_plugin_compiles(self)`
- `test_attack_layer_json` (line 43) `def test_attack_layer_json(self)`
- `test_scenario_expected_detections_are_namespaced` (line 49) `def test_scenario_expected_detections_are_namespaced(self)`

#### `test_runner.py`
**Path:** `tests/test_runner.py`

**Classes:**
- `RunnerYamlTests` (line 25) `class RunnerYamlTests(TestCase)`

**Methods:**
- `test_fallback_parses_maps_sequences_and_block_scalars` (line 26) `def test_fallback_parses_maps_sequences_and_block_scalars(self)`
- `test_fallback_fails_loudly_on_garbage` (line 36) `def test_fallback_fails_loudly_on_garbage(self)`
- `test_fallback_agrees_with_loader_on_real_scenarios` (line 40) `def test_fallback_agrees_with_loader_on_real_scenarios(self)`

#### `test_tasking.py`
**Path:** `tests/test_tasking.py`

**Classes:**
- `TaskingTests` (line 17) `class TaskingTests(TestCase)`

**Methods:**
- `test_lzss_roundtrip` (line 18) `def test_lzss_roundtrip(self)`
- `test_frame_roundtrip_all_modes` (line 24) `def test_frame_roundtrip_all_modes(self)`
- `test_aes_requires_key` (line 32) `def test_aes_requires_key(self)`
- `test_bad_magic` (line 36) `def test_bad_magic(self)`
- `test_truncated` (line 40) `def test_truncated(self)`
- `test_c_interop_when_built` (line 45) `def test_c_interop_when_built(self)`
- `test_c_unpack_interop_when_built` (line 57) `def test_c_unpack_interop_when_built(self)`
- `test_c_rejects_orig_zero_with_payload` (line 77) `def test_c_rejects_orig_zero_with_payload(self)`
- `test_lying_orig_rejected` (line 90) `def test_lying_orig_rejected(self)`

#### `test_validate.py`
**Path:** `tests/test_validate.py`

**Classes:**
- `BenignSemanticsTests` (line 21) `class BenignSemanticsTests(TestCase)`

**Functions:**
- `_yaml_available` (line 13) `def _yaml_available()`

**Methods:**
- `test_sigma_fp_on_benign_profile_is_not_a_failure` (line 22) `def test_sigma_fp_on_benign_profile_is_not_a_failure(self)`
- `test_expectations_cross_check_warns_without_signal` (line 39) `def test_expectations_cross_check_warns_without_signal(self)`
- `test_expectations_cross_check_passes_when_supported` (line 57) `def test_expectations_cross_check_passes_when_supported(self)`
- `test_precision_reported_with_and_without_known_fp` (line 72) `def test_precision_reported_with_and_without_known_fp(self)`

#### `__init__.py`
**Path:** `ww/__init__.py`
**File Doc:** *WhiteWraith: differential-detection research harness.*

*No symbols extracted*

#### `cli.py`
**Path:** `ww/cli.py`
**File Doc:** *ww CLI: build, pack, run, validate, report, keygen, verify.*

**Functions:**
- `_key` (line 21) `def _key(arg)`
- `_ensure_key` (line 25) `def _ensure_key(path)`
- `cmd_build` (line 33) `def cmd_build(args)`
- `cmd_pack` (line 40) `def cmd_pack(args)`
- `cmd_keygen` (line 49) `def cmd_keygen(args)`
- `cmd_run` (line 63) `def cmd_run(args)`
- `cmd_validate` (line 92) `def cmd_validate(args)`
- `cmd_report` (line 105) `def cmd_report(args)`
- `cmd_verify` (line 117) `def cmd_verify(args)`
- `cmd_collect` (line 130) `def cmd_collect(args)`
- `cmd_lazyc2` (line 139) `def cmd_lazyc2(args)`
- `cmd_ratkey` (line 149) `def cmd_ratkey(args)`
- `cmd_cbeacon` (line 159) `def cmd_cbeacon(argv)`
- `build_parser` (line 176) `def build_parser()`
- `main` (line 251) `def main(argv)`

#### `collector.py`
**Path:** `ww/collector.py`
**File Doc:** *Ground-truth collector: strace syscall trace + launcher memory events (+ optional pcap).*

**Classes:**
- `CollectResult` (line 28) `class CollectResult`

**Functions:**
- `_backed_from_fd` (line 42) `def _backed_from_fd(fd)`
- `parse_strace` (line 53) `def parse_strace(text, t0_ns, run_dir)`
- `_read_pcap` (line 132) `def _read_pcap(path)`
- `run` (line 191) `def run(cmd, outdir, capture, iface, timeout, env)` - *Run the launcher under strace and collect every observable event.*

**Methods:**
- `merged` (line 37) `def merged(self)`

#### `hostctl.py`
**Path:** `ww/hostctl.py`
**File Doc:** *Resident CVM host client.  `build/bin/ww_host` keeps compiled CVM modules in memory; this wrapper drives it over a line protocol and compiles C sources to CVM without touching disk (WW deframes source -> memfd -> miniGCC -> ld -> CVM bytes).*

**Classes:**
- `CvmHostError` (line 22) `class CvmHostError(RuntimeError)`
- `CvmHost` (line 26) `class CvmHost` - *One long-lived ww_host process; module state survives between calls.*

**Functions:**
- `compile_cvm` (line 103) `def compile_cvm(source, pack, emit)` - *Compile C source to CVM in memory; returns the module bytes.*

**Methods:**
- `__init__` (line 29) `def __init__(self, binary)`
- `start` (line 33) `def start(self)`
- `_read` (line 47) `def _read(self)`
- `request` (line 54) `def request(self, line)`
- `load` (line 62) `def load(self, slot, data)`
- `call` (line 65) `def call(self, slot, func, args)`
- `drop` (line 69) `def drop(self, slot)`
- `jit` (line 72) `def jit(self, slot, enabled)`
- `list` (line 75) `def list(self)`
- `stop` (line 89) `def stop(self)`

#### `lazyc2_link.py`
**Path:** `ww/lazyc2_link.py`
**File Doc:** *lazyc2 protocol client: AES-256-CFB envelope, /command/{id} GET poll and POST report.  Wire format matches LazyOwn's lazyc2.py: body = base64( IV(16) || AES-256-CFB(key, IV, plaintext) ) optional header X-Signature = HMAC-SHA256(rat_key, raw_body).hexdigest() (GET polls sign the empty body, so that signature is static per rat key)*

**Classes:**
- `LazyC2Link` (line 137) `class LazyC2Link`

**Functions:**
- `_cfb` (line 26) `def _cfb()`
- `encrypt` (line 34) `def encrypt(data, key)`
- `decrypt` (line 42) `def decrypt(body, key)`
- `load_key` (line 51) `def load_key(path)`
- `_is_sealed` (line 65) `def _is_sealed(value)`
- `_load_payload_rat_key` (line 69) `def _load_payload_rat_key(path)` - *Resolve rat_key through LazyOwn's load_payload (vault + env overrides).

The vault resolves relative to the LazyOwn checkout, so it runs in a
subprocess with cwd set there - exactly the environment lazyc2.py has.*
- `load_rat_key` (line 100) `def load_rat_key(spec)` - *Resolve a rat key: literal, @payload.json, or WW_LAZYC2_RAT_KEY.

@payload.json goes through LazyOwn's own ``core.config.load_payload`` when
the checkout is importable, so vault-sealed values and environment
overrides resolve exactly as the C2 server sees them.*
- `_local_ips` (line 124) `def _local_ips()`

**Methods:**
- `__init__` (line 138) `def __init__(self, url, client_id, key, key_path, rat_key, verify_tls, timeout)`
- `_request` (line 158) `def _request(self, path, body, method)`
- `poll` (line 170) `def poll(self)` - *Fetch and decrypt the next queued command, if any.*
- `report` (line 180) `def report(self, command, output, extra)` - *Send one report through the classic beacon channel.*
- `report_manifest` (line 199) `def report_manifest(self, manifest_path, command)`

#### `manifest.py`
**Path:** `ww/manifest.py`
**File Doc:** *Oracle manifest: build, validate, sign and verify with ssh-keygen (ed25519).*

**Functions:**
- `load_schema` (line 17) `def load_schema()`
- `validate` (line 21) `def validate(manifest)` - *Return a list of schema errors (empty when valid).*
- `write` (line 31) `def write(manifest, path)`
- `keygen` (line 40) `def keygen(key_path)` - *Create an ed25519 signing key plus an allowed_signers file (idempotent).*
- `sign` (line 60) `def sign(path, key_path, namespace)` - *Detach-sign a manifest: produces <path>.sig next to it.*
- `verify` (line 77) `def verify(path, allowed_signers, identity, namespace)` - *Verify a detached signature against an allowed_signers file.*
- `sha256_file` (line 101) `def sha256_file(path)`
- `merkle_root` (line 114) `def merkle_root(leaves)` - *sha256 binary Merkle root over sorted hex leaf digests.*
- `pack_files` (line 128) `def pack_files(run_dir)` - *Hash every raw evidence file in a run directory (manifest/signature excluded).*
- `pack_binding` (line 142) `def pack_binding(run_dir)`
- `verify_pack` (line 147) `def verify_pack(manifest, run_dir)` - *Return pack-binding errors: missing, modified or unbound evidence files.*
- `have_ssh_keygen` (line 162) `def have_ssh_keygen()`

#### `report.py`
**Path:** `ww/report.py`
**File Doc:** *Differential coverage matrix across the three execution profiles.*

**Functions:**
- `_is_vdso` (line 24) `def _is_vdso(ev_by_addr, addr)`
- `signals` (line 29) `def signals(man)`
- `matrix` (line 79) `def matrix(run_dir)`
- `to_markdown` (line 88) `def to_markdown(m)`

#### `runner.py`
**Path:** `ww/runner.py`
**File Doc:** *Scenario runner: tasking -> launcher -> collector -> signed oracle manifest.*

**Classes:**
- `Scenario` (line 33) `class Scenario`

**Functions:**
- `_simple_yaml` (line 49) `def _simple_yaml(text)` - *Tiny YAML subset loader for scenario.yaml; prefers PyYAML when installed.*
- `_fallback_yaml` (line 59) `def _fallback_yaml(text)` - *Indentation parser: nested maps, block sequences, inline lists, block scalars.*
- `_scalar` (line 107) `def _scalar(v)`
- `load_scenario` (line 119) `def load_scenario(path)`
- `profile_label` (line 141) `def profile_label(profile, c_mode)`
- `load_key` (line 145) `def load_key(path)`
- `run_profile` (line 154) `def run_profile(scenario, profile, c_mode, outdir, tasking_mode, key, sign_key, capture, lazyc2_url, lazyc2_key)`
- `run_host_scenario` (line 258) `def run_host_scenario(scenario, outroot, sign_key, capture, lazyc2_url, lazyc2_key)`
- `run_benign_scenario` (line 323) `def run_benign_scenario(scenario, outroot, sign_key, capture, sample_ms, lazyc2_url, lazyc2_key)` - *Sample a benign workload with the same sampler: a negative corpus for the rule pack.*
- `run_scenario` (line 389) `def run_scenario(scenario, outroot, tasking_mode, key, sign_key, profiles, c_modes, capture, lazyc2_url, lazyc2_key)`
- `latest_run` (line 434) `def latest_run(scenario_id, artifacts_root)`
- `manifests_in` (line 442) `def manifests_in(run_dir)`
- `parse_block` (line 68) `def parse_block(i, indent)`

#### `tasking.py`
**Path:** `ww/tasking.py`
**File Doc:** *WWT1 tasking frame: LZSS (Okumura EI=11/EJ=4), AES-256-CFB, or both.*

**Classes:**
- `_BitWriter` (line 30) `class _BitWriter`
- `_BitReader` (line 52) `class _BitReader`

**Functions:**
- `lzss_encode` (line 75) `def lzss_encode(data)`
- `lzss_decode` (line 133) `def lzss_decode(data, outlen)`
- `_cfb` (line 168) `def _cfb()`
- `_aes_cfb_encrypt` (line 176) `def _aes_cfb_encrypt(plain, key, iv)`
- `_aes_cfb_decrypt` (line 183) `def _aes_cfb_decrypt(cipher, key, iv)`
- `pack` (line 190) `def pack(data, mode, key)`
- `unpack` (line 208) `def unpack(frame, key)`

**Methods:**
- `__init__` (line 31) `def __init__(self)`
- `bit` (line 36) `def bit(self, one)`
- `flush` (line 45) `def flush(self)`
- `__init__` (line 53) `def __init__(self, data)`
- `bits` (line 59) `def bits(self, n)`

#### `validate.py`
**Path:** `ww/validate.py`
**File Doc:** *Rule pack validation: YARA, Sigma (subset), Suricata content, plus engine skips.*

**Classes:**
- `RuleResult` (line 19) `class RuleResult`
- `Report` (line 33) `class Report`

**Functions:**
- `_load_manifests` (line 88) `def _load_manifests(run_dir, scenario_id)`
- `_expected` (line 101) `def _expected(man, engine, rule)`
- `validate_yara` (line 105) `def validate_yara(manifests, report, rules_dir)`
- `_event_matches` (line 180) `def _event_matches(ev, selection)`
- `_normalized_events` (line 209) `def _normalized_events(man)`
- `validate_sigma` (line 245) `def validate_sigma(manifests, report, rules_dir)`
- `_suricata_content` (line 284) `def _suricata_content(rule_text)`
- `validate_suricata` (line 307) `def validate_suricata(manifests, report, rules_dir)`
- `validate_other` (line 352) `def validate_other(manifests, report, rules_dir)`
- `validate_canary_contract` (line 379) `def validate_canary_contract(manifests, report)`
- `validate_expectations` (line 412) `def validate_expectations(manifests, report)` - *Cross-check hand-authored expected_detections against measured signals.*
- `validate_pack` (line 442) `def validate_pack(manifests, report)`
- `validate_schema` (line 458) `def validate_schema(manifests, report)`
- `run_validation` (line 475) `def run_validation(run_dir, scenario_id, rules_dir)`

**Methods:**
- `as_dict` (line 28) `def as_dict(self)`
- `add` (line 36) `def add(self, r)`
- `summary` (line 39) `def summary(self)`
- `failed` (line 65) `def failed(self)`
- `to_markdown` (line 68) `def to_markdown(self)`

### S (1 files)

#### `ww_jump.S`
**Path:** `core/ww_jump.S`

**Functions:**
- `ww_elf_jump` (line 4)

### SH (4 files)

#### `deploy.sh`
**Path:** `deploy.sh`
**File Doc:** *deploy.sh -- one-liner deploy via deploynator (generic per-repo script). Deployed by deploynator: detects its own directory, ensures tooling, then releases this repo. Usage: ./deploy.sh                    # patch release (smallest bump) ./deploy.sh feat --dry-run     # preview a minor release ./deploy.sh fix --no-test      # patch release skipping tests*

**Functions:**
- `ensure_pkg` (line 22) - *Install or update one package (best effort: works offline with current versions, on PEP 668 systems, and before the PyPI upload via git fallback).*

#### `install.sh`
**Path:** `install.sh`

*No symbols extracted*

#### `release.sh`
**Path:** `scripts/release.sh`

*No symbols extracted*

#### `run_all.sh`
**Path:** `tests/run_all.sh`

*No symbols extracted*
