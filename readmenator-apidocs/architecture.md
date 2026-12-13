# whitewraith Architecture and Execution Flows

[Back to index](index.md)

## Architecture Overview

13 components stacked in 2 dependency tiers (weighted Eades-Lin-Smyth ordering: arrows point from dependent to dependency, top to bottom). Labels are import counts, thick arrows the top quartile; 0 transitively implied edges are omitted. Dashed red arrows are upward dependencies: the smallest set of imports that closes every cycle and breaks the layering. Cyan components hold entry points. Interactive version: `readmenator-apidocs/index.html#/flows`.

```mermaid
flowchart TB
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    subgraph lane_0["Tier 1 - entry / orchestration"]
        direction LR
        n_c0["core: ww_beacon<br/>9 files, 81 symbols<br/>Core / utility"]:::default
        n_d_ww["ww<br/>5 files, 50 symbols<br/>Core / utility"]:::default
        n_d_tools["tools<br/>1 files, 2 symbols<br/>Core / utility"]:::default
        n_d_scripts["scripts<br/>1 files, 0 symbols<br/>Core / utility"]:::default
        n_d_scenarios["scenarios<br/>5 files, 8 symbols<br/>Presentation / entry"]:::default
        n_d_rules["rules<br/>1 files, 5 symbols<br/>Business logic"]:::default
        n_d_oracle["oracle<br/>1 files, 3 symbols<br/>Core / utility"]:::default
        n_d__root_["(root)<br/>3 files, 1 symbols<br/>Core / utility"]:::entry
        n_c5["ww: hostctl<br/>1 files, 13 symbols<br/>Core / utility"]:::default
        n_c3["ww: cli<br/>3 files, 39 symbols<br/>Core / utility"]:::entry
        n_c2["ww: __init__<br/>1 files, 0 symbols<br/>Core / utility"]:::default
    end
    subgraph lane_1["Tier 2 - foundation"]
        direction LR
        n_c4["core: ww_slot<br/>3 files, 31 symbols<br/>Core / utility"]:::default
        n_c1["core: ww_launch<br/>7 files, 100 symbols<br/>Core / utility"]:::default
    end
    n_c0 -->|"1"| n_c1
    n_c0 -->|"1"| n_c4
    n_c0 ~~~ n_c4
```

---

## Execution Flows

Entry points are scored from `__main__` guards, `main` functions, entry-style names and files, and call-graph sources. Each flow walks resolved calls in call-site order (depth <= 4, <= 40 steps); numbers give the call order, dashed arrows revisit an already expanded callee, red arrows are recursion. Interactive version with zoom and per-node docs: `readmenator-apidocs/index.html#/flows`.

### `ww_beacon.main`

`core/ww_beacon.c:622`, score 11: `main` in a compiled-language file; entry-style name `main`.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_core_ww_beacon_c__main["ww_beacon.main<br/>ww_beacon.c:622"]:::entry
    n_core_ww_beacon_c__now_ms["ww_beacon.now_ms<br/>ww_beacon.c:83"]:::default
    n_core_ww_beacon_c__usage["ww_beacon.usage<br/>ww_beacon.c:613"]:::default
    n_core_ww_beacon_c__c2_add["ww_beacon.c2_add<br/>ww_beacon.c:422"]:::default
    n_core_ww_crypto_h__ww_key_load["ww_crypto.ww_key_load<br/>ww_crypto.h:11"]:::external
    n_core_ww_crypto_h__ww_rat_key_resolve["ww_crypto.ww_rat_key_resolve<br/>ww_crypto.h:17"]:::external
    n_core_ww_beacon_c__c2_report["ww_beacon.c2_report<br/>ww_beacon.c:172"]:::default
    n_core_ww_beacon_c__local_ips["ww_beacon.local_ips<br/>ww_beacon.c:150"]:::default
    n_core_ww_crypto_h__ww_json_escape["ww_crypto.ww_json_escape<br/>ww_crypto.h:16"]:::external
    n_core_ww_beacon_c__xor_apply["ww_beacon.xor_apply<br/>ww_beacon.c:103"]:::default
    n_core_ww_crypto_h__ww_xor_apply["ww_crypto.ww_xor_apply<br/>ww_crypto.h:10"]:::external
    n_core_ww_crypto_h__ww_envelope_encrypt["ww_crypto.ww_envelope_encrypt<br/>ww_crypto.h:12"]:::external
    n_core_ww_http_h__ww_http_request["ww_http.ww_http_request<br/>ww_http.h:13"]:::external
    n_core_ww_beacon_c__c2_poll["ww_beacon.c2_poll<br/>ww_beacon.c:110"]:::default
    n_core_ww_crypto_h__ww_envelope_decrypt["ww_crypto.ww_envelope_decrypt<br/>ww_crypto.h:13"]:::external
    n_core_ww_beacon_c__dispatch["ww_beacon.dispatch<br/>ww_beacon.c:431"]:::default
    n_core_ww_crypto_h__ww_hex_decode["ww_crypto.ww_hex_decode<br/>ww_crypto.h:7"]:::external
    n_core_ww_beacon_c__out_printf["ww_beacon.out_printf<br/>ww_beacon.c:241"]:::default
    n_core_ww_beacon_c__op_execute["ww_beacon.op_execute<br/>ww_beacon.c:275"]:::default
    n_core_ww_beacon_c__compile_source["ww_beacon.compile_source<br/>ww_beacon.c:260"]:::default
    n_core_ww_pipeline_h__ww_pipeline_compile["ww_pipeline.ww_pipeline_compile<br/>ww_pipeline.h:18"]:::external
    n_core_ww_pipeline_h__ww_compile_free["ww_pipeline.ww_compile_free<br/>ww_pipeline.h:20"]:::external
    n_core_ww_slot_h__ww_slot_load["ww_slot.ww_slot_load<br/>ww_slot.h:19"]:::external
    n_core_ww_slot_h__ww_slot_call["ww_slot.ww_slot_call<br/>ww_slot.h:21"]:::external
    n_core_ww_slot_h__ww_slot_drop["ww_slot.ww_slot_drop<br/>ww_slot.h:23"]:::external
    n_core_ww_beacon_c__op_load["ww_beacon.op_load<br/>ww_beacon.c:303"]:::default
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

`core/ww_host.c:120`, score 11: `main` in a compiled-language file; entry-style name `main`.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_core_ww_host_c__main["ww_host.main<br/>ww_host.c:120"]:::entry
    n_core_ww_host_c__cmd_load["ww_host.cmd_load<br/>ww_host.c:50"]:::default
    n_core_ww_host_c__hex_decode["ww_host.hex_decode<br/>ww_host.c:29"]:::default
    n_core_ww_host_c__hexval["ww_host.hexval<br/>ww_host.c:18"]:::default
    n_core_ww_slot_h__ww_slot_load["ww_slot.ww_slot_load<br/>ww_slot.h:19"]:::external
    n_core_ww_slot_h__ww_slot_find["ww_slot.ww_slot_find<br/>ww_slot.h:18"]:::external
    n_core_ww_host_c__cmd_call["ww_host.cmd_call<br/>ww_host.c:81"]:::default
    n_core_ww_slot_h__ww_slot_call["ww_slot.ww_slot_call<br/>ww_slot.h:21"]:::external
    n_core_ww_slot_h__ww_slot_list["ww_slot.ww_slot_list<br/>ww_slot.h:25"]:::external
    n_core_ww_slot_h__ww_slot_drop["ww_slot.ww_slot_drop<br/>ww_slot.h:23"]:::external
    n_core_ww_host_c__cmd_jit["ww_host.cmd_jit<br/>ww_host.c:103"]:::default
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

`core/ww_launch.c:849`, score 11: `main` in a compiled-language file; entry-style name `main`.

Call tree:

```mermaid
flowchart LR
    classDef default fill:#111827,stroke:#38bdf8,color:#e5e7eb;
    classDef entry fill:#0e7490,stroke:#22d3ee,color:#ecfeff,stroke-width:2px;
    classDef external fill:#1a1530,stroke:#a78bfa,color:#ede9fe;
    n_core_ww_launch_c__main["ww_launch.main<br/>ww_launch.c:849"]:::entry
    n_core_ww_launch_c__usage["ww_launch.usage<br/>ww_launch.c:838"]:::default
    n_core_ww_launch_c__load_key["ww_launch.load_key<br/>ww_launch.c:212"]:::default
    n_core_ww_launch_c__read_file["ww_launch.read_file<br/>ww_launch.c:201"]:::default
    n_core_ww_launch_c__die["ww_launch.die<br/>ww_launch.c:139"]:::default
    n_core_ww_launch_c__read_fd_all["ww_launch.read_fd_all<br/>ww_launch.c:168"]:::default
    n_core_ww_launch_c__env_or["ww_launch.env_or<br/>ww_launch.c:831"]:::default
    n_core_ww_launch_c__run_bof["ww_launch.run_bof<br/>ww_launch.c:630"]:::default
    n_core_ww_launch_c__find_canary["ww_launch.find_canary<br/>ww_launch.c:274"]:::default
    n_core_ww_launch_c__canary_contract_ok["ww_launch.canary_contract_ok<br/>ww_launch.c:256"]:::default
    n_core_ww_launch_c__ev["ww_launch.ev<br/>ww_launch.c:78"]:::default
    n_core_ww_launch_c__now_ns["ww_launch.now_ns<br/>ww_launch.c:71"]:::default
    n_core_ww_launch_c__jesc["ww_launch.jesc<br/>ww_launch.c:92"]:::default
    n_core_ww_loader_h__ww_bof_load_file["ww_loader.ww_bof_load_file<br/>ww_loader.h:18"]:::external
    n_ww_validate_py__failed["validate.Report.failed<br/>validate.py:61"]:::external
    n_core_ww_loader_h__ww_bof_release["ww_loader.ww_bof_release<br/>ww_loader.h:16"]:::external
    n_core_ww_loader_h__ww_bof_invoke["ww_loader.ww_bof_invoke<br/>ww_loader.h:19"]:::external
    n_core_ww_launch_c__sample_child["ww_launch.sample_child<br/>ww_launch.c:531"]:::default
    n_core_ww_launch_c__proc_alive["ww_launch.proc_alive<br/>ww_launch.c:510"]:::default
    n_core_ww_launch_c__backed_kind["ww_launch.backed_kind<br/>ww_launch.c:334"]:::default
    n_core_ww_launch_c__seen_region["ww_launch.seen_region<br/>ww_launch.c:351"]:::default
    n_core_ww_launch_c__scan_region["ww_launch.scan_region<br/>ww_launch.c:448"]:::default
    n_core_ww_launch_c__scan_should["ww_launch.scan_should<br/>ww_launch.c:383"]:::default
    n_core_ww_launch_c__memmem_find["ww_launch.memmem_find<br/>ww_launch.c:415"]:::default
    n_core_ww_launch_c__seen_magic["ww_launch.seen_magic<br/>ww_launch.c:369"]:::default
    n_core_ww_launch_c__dump_mem["ww_launch.dump_mem<br/>ww_launch.c:426"]:::default
    n_core_ww_launch_c__scan_mark_done["ww_launch.scan_mark_done<br/>ww_launch.c:406"]:::default
    n_ww_manifest_py__write["manifest.write<br/>manifest.py:31"]:::external
    n_core_ww_launch_c__main -.->|"recursion"| n_core_ww_launch_c__main
    n_core_ww_launch_c__main -->|"1"| n_core_ww_launch_c__usage
    n_core_ww_launch_c__main -->|"2"| n_core_ww_launch_c__load_key
    n_core_ww_launch_c__load_key -->|"1"| n_core_ww_launch_c__read_file
    n_core_ww_launch_c__read_file -->|"1"| n_core_ww_launch_c__die
    n_core_ww_launch_c__read_file -->|"2"| n_core_ww_launch_c__read_fd_all
    n_core_ww_launch_c__read_fd_all -.-> n_core_ww_launch_c__die
    n_core_ww_launch_c__main -->|"3"| n_core_ww_launch_c__env_or
    n_core_ww_launch_c__main -.-> n_core_ww_launch_c__die
    n_core_ww_launch_c__main -->|"4"| n_core_ww_launch_c__run_bof
    n_core_ww_launch_c__run_bof -.-> n_core_ww_launch_c__read_file
    n_core_ww_launch_c__run_bof -->|"1"| n_core_ww_launch_c__find_canary
    n_core_ww_launch_c__find_canary -->|"1"| n_core_ww_launch_c__canary_contract_ok
    n_core_ww_launch_c__find_canary -->|"2"| n_core_ww_launch_c__ev
    n_core_ww_launch_c__ev -->|"1"| n_core_ww_launch_c__now_ns
    n_core_ww_launch_c__find_canary -->|"3"| n_core_ww_launch_c__jesc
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
    n_core_ww_launch_c__scan_region -->|"5"| n_core_ww_launch_c__scan_mark_done
    n_core_ww_launch_c__run_bof -->|"7"| n_ww_manifest_py__write
    linkStyle 0,20,23,25 stroke:#f87171,stroke-width:2px;
```

Cross-file sequence:

```mermaid
sequenceDiagram
    autonumber
    participant p_core_ww_launch_c as ww_launch.c
    participant p_core_ww_loader_h as ww_loader.h
    participant p_ww_validate_py as validate.py
    participant p_ww_manifest_py as manifest.py
    p_core_ww_launch_c->>p_core_ww_loader_h: ww_bof_load_file()
    p_core_ww_launch_c->>p_ww_validate_py: Report.failed()
    p_core_ww_launch_c->>p_core_ww_loader_h: ww_bof_release()
    p_core_ww_launch_c->>p_core_ww_loader_h: ww_bof_invoke()
    p_core_ww_launch_c->>p_ww_manifest_py: write()
```

---
