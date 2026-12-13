```mermaid
graph LR
    core_ww_beacon["core: ww_beacon"]
    core_ww_launch["core: ww_launch"]
    ww___init__["ww: __init__"]
    ww_cli["ww: cli"]
    core_ww_slot["core: ww_slot"]
    ww_hostctl["ww: hostctl"]
    core_ww_beacon -- "calls into" --> core_ww_launch
    core_ww_beacon -- "calls into" --> core_ww_slot
    ww___init__ -- "calls into" --> ww_cli
    ww___init__ -- "calls into" --> ww_hostctl
    ww_cli -- "depends on" --> ww___init__
    ww_hostctl -- "calls into" --> ww_cli
    click core_ww_beacon href "./core_ww_beacon.md" "Details"
    click ww___init__ href "./ww___init__.md" "Details"
```

## Details

Static architecture map of 57 files (c, h, py, sh) in 6 components: core: ww_beacon, core: ww_launch, ww: __init__, ww: cli, core: ww_slot, ww: hostctl. Structure is extracted statically without LLM calls; component prose may be enriched locally.

### core: ww_beacon (1)

core: ww_beacon groups 10 files (c, h) around WW_CRYPTO_H, ww_hex_decode, ww_b64_encode, ww_b64_decode, ww_xor_apply.

**Related Classes/Methods**:

- <a href="../core/ww_crypto.h#L2-L6">core/ww_crypto.h::WW_CRYPTO_H</a>
- <a href="../core/ww_crypto.h">core/ww_crypto.h::ww_hex_decode</a>
- <a href="../core/ww_crypto.h">core/ww_crypto.h::ww_b64_encode</a>
- <a href="../core/ww_crypto.h">core/ww_crypto.h::ww_b64_decode</a>
- <a href="../core/ww_crypto.h">core/ww_crypto.h::ww_xor_apply</a>
- <a href="../core/ww_crypto.h">core/ww_crypto.h::ww_key_load</a>
- <a href="../core/ww_crypto.h">core/ww_crypto.h::ww_envelope_encrypt</a>
- <a href="../core/ww_crypto.h">core/ww_crypto.h::ww_envelope_decrypt</a>

### core: ww_launch (2)

core: ww_launch groups 7 files (c, h) around WW_LZSS_H, ww_lzss_encode, ww_lzss_decode, ww_lzss_scrub, WW_LOADER_H. ww_execveat: if defined(__GLIBC__) && (__GLIBC__ < 2 || (__GLIBC__ == 2 &&...

**Related Classes/Methods**:

- <a href="../core/ww_lzss.h#L2-L6">core/ww_lzss.h::WW_LZSS_H</a>
- <a href="../core/ww_lzss.h">core/ww_lzss.h::ww_lzss_encode</a>
- <a href="../core/ww_lzss.h">core/ww_lzss.h::ww_lzss_decode</a>
- <a href="../core/ww_lzss.h#L9-L11">core/ww_lzss.h::ww_lzss_scrub</a>
- <a href="../core/ww_loader.h#L2-L6">core/ww_loader.h::WW_LOADER_H</a>
- <a href="../core/ww_loader.h#L7-L15">core/ww_loader.h::ww_bof_ctx</a>
- <a href="../core/ww_loader.h">core/ww_loader.h::ww_bof_release</a>
- <a href="../core/ww_loader.h">core/ww_loader.h::ww_bof_load</a>

### ww: __init__ (3)

ww: __init__ groups 7 files (py) around step, deco, find_step, _payload, _pack. Minimal stdlib BDD runner: Gherkin features + regex step registry.

**Related Classes/Methods**:

- <a href="../tests/bdd.py">tests/bdd.py::step</a>
- <a href="../tests/bdd.py#L27-L33">tests/bdd.py::deco</a>
- <a href="../tests/bdd.py#L34-L44">tests/bdd.py::find_step</a>
- <a href="../tests/bdd.py#L45-L50">tests/bdd.py::_payload</a>
- <a href="../tests/bdd.py#L51-L55">tests/bdd.py::_pack</a>
- <a href="../tests/bdd.py#L56-L64">tests/bdd.py::_pack_nokey</a>
- <a href="../tests/bdd.py#L65-L69">tests/bdd.py::_unpack_same</a>
- <a href="../tests/bdd.py#L70-L75">tests/bdd.py::_pack_failed</a>

### ww: cli (4)

ww: cli groups 4 files (py) around encrypt, decrypt, load_key, _is_sealed, _load_payload_rat_key. SDD checks: the specs in docs/ and the schema must match the implementation.

**Related Classes/Methods**:

- <a href="../ww/lazyc2_link.py#L25-L32">ww/lazyc2_link.py::encrypt</a>
- <a href="../ww/lazyc2_link.py#L33-L41">ww/lazyc2_link.py::decrypt</a>
- <a href="../ww/lazyc2_link.py#L42-L55">ww/lazyc2_link.py::load_key</a>
- <a href="../ww/lazyc2_link.py#L56-L59">ww/lazyc2_link.py::_is_sealed</a>
- <a href="../ww/lazyc2_link.py#L60-L90">ww/lazyc2_link.py::_load_payload_rat_key</a>
- <a href="../ww/lazyc2_link.py#L91-L114">ww/lazyc2_link.py::load_rat_key</a>
- <a href="../ww/lazyc2_link.py#L115-L127">ww/lazyc2_link.py::_local_ips</a>
- <a href="../ww/lazyc2_link.py">ww/lazyc2_link.py::LazyC2Link</a>

### core: ww_slot (5)

core: ww_slot groups 3 files (c, h) around WW_SLOT_H, WW_MAX_SLOTS, ww_slot, ww_slot_find, ww_slot_load.

**Related Classes/Methods**:

- <a href="../core/ww_slot.h#L2-L9">core/ww_slot.h::WW_SLOT_H</a>
- <a href="../core/ww_slot.h#L10-L11">core/ww_slot.h::WW_MAX_SLOTS</a>
- <a href="../core/ww_slot.h#L12-L17">core/ww_slot.h::ww_slot</a>
- <a href="../core/ww_slot.h">core/ww_slot.h::ww_slot_find</a>
- <a href="../core/ww_slot.h#L19-L20">core/ww_slot.h::ww_slot_load</a>
- <a href="../core/ww_slot.h#L21-L22">core/ww_slot.h::ww_slot_call</a>
- <a href="../core/ww_slot.h">core/ww_slot.h::ww_slot_drop</a>
- <a href="../core/ww_slot.h">core/ww_slot.h::ww_slot_destroy_all</a>

### ww: hostctl (6)

ww: hostctl groups 2 files (py) around CvmHostError, CvmHost, __init__, start, _read. Resident CVM host client.

**Related Classes/Methods**:

- <a href="../ww/hostctl.py#L22-L25">ww/hostctl.py::CvmHostError</a>
- <a href="../ww/hostctl.py#L26-L28">ww/hostctl.py::CvmHost</a>
- <a href="../ww/hostctl.py#L29-L32">ww/hostctl.py::__init__</a>
- <a href="../ww/hostctl.py#L33-L46">ww/hostctl.py::start</a>
- <a href="../ww/hostctl.py#L47-L53">ww/hostctl.py::_read</a>
- <a href="../ww/hostctl.py#L54-L61">ww/hostctl.py::request</a>
- <a href="../ww/hostctl.py#L62-L64">ww/hostctl.py::load</a>
- <a href="../ww/hostctl.py#L65-L68">ww/hostctl.py::call</a>
