```mermaid
graph LR
    core_ww_beacon["core: ww_beacon"]
    core_ww_launch["core: ww_launch"]
    ww___init__["ww: __init__"]
    core_ww_slot["core: ww_slot"]
    ww_cli["ww: cli"]
    ww_hostctl["ww: hostctl"]
    core_ww_beacon -- "calls into" --> core_ww_launch
    core_ww_beacon -- "calls into" --> core_ww_slot
    ww___init__ -- "calls into" --> ww_cli
    ww___init__ -- "calls into" --> ww_hostctl
    ww_hostctl -- "calls into" --> ww_cli
    click core_ww_beacon href "./core_ww_beacon.md" "Details"
```

## Details

Static architecture map of 52 files (c, h, py, sh) in 6 components: core: ww_beacon, core: ww_launch, ww: __init__, core: ww_slot, ww: cli, ww: hostctl. Structure is extracted statically without LLM calls; component prose may be enriched locally.

### core: ww_beacon (1)

core: ww_beacon groups 10 files (c, h) around WW_IO_H, ww_memfd_new, ww_write_all, ww_read_fd_all, ww_read_file.

**Related Classes/Methods**:

- <a href="../core/ww_io.h#L2-L6">core/ww_io.h::WW_IO_H</a>
- <a href="../core/ww_io.h">core/ww_io.h::ww_memfd_new</a>
- <a href="../core/ww_io.h">core/ww_io.h::ww_write_all</a>
- <a href="../core/ww_io.h">core/ww_io.h::ww_read_fd_all</a>
- <a href="../core/ww_io.h#L10-L12">core/ww_io.h::ww_read_file</a>
- <a href="../core/ww_crypto.h#L2-L6">core/ww_crypto.h::WW_CRYPTO_H</a>
- <a href="../core/ww_crypto.h">core/ww_crypto.h::ww_hex_decode</a>
- <a href="../core/ww_crypto.h">core/ww_crypto.h::ww_b64_encode</a>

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

ww: __init__ groups 4 files (py) around LazyC2LinkTests, test_envelope_roundtrip, test_envelope_matches_lazyc2_wire_format, test_key_loading, MockLazyC2ServerTests.

**Related Classes/Methods**:

- <a href="../tests/test_lazyc2_link.py">tests/test_lazyc2_link.py::LazyC2LinkTests</a>
- <a href="../tests/test_lazyc2_link.py#L14-L19">tests/test_lazyc2_link.py::test_envelope_roundtrip</a>
- <a href="../tests/test_lazyc2_link.py#L20-L30">tests/test_lazyc2_link.py::test_envelope_matches_lazyc2_wire_format</a>
- <a href="../tests/test_lazyc2_link.py#L31-L42">tests/test_lazyc2_link.py::test_key_loading</a>
- <a href="../tests/test_lazyc2_link.py">tests/test_lazyc2_link.py::MockLazyC2ServerTests</a>
- <a href="../tests/test_lazyc2_link.py#L44-L51">tests/test_lazyc2_link.py::test_report_reaches_lazyc2_wire_protocol</a>
- <a href="../tests/test_lazyc2_link.py">tests/test_lazyc2_link.py::Handler</a>
- <a href="../tests/test_lazyc2_link.py#L53-L60">tests/test_lazyc2_link.py::do_POST</a>

### core: ww_slot (4)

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

### ww: cli (5)

ww: cli groups 3 files (py) around encrypt, decrypt, load_key, _is_sealed, _load_payload_rat_key. ww CLI: build, pack, run, validate, report, keygen, verify.

**Related Classes/Methods**:

- <a href="../ww/lazyc2_link.py#L25-L32">ww/lazyc2_link.py::encrypt</a>
- <a href="../ww/lazyc2_link.py#L33-L41">ww/lazyc2_link.py::decrypt</a>
- <a href="../ww/lazyc2_link.py#L42-L55">ww/lazyc2_link.py::load_key</a>
- <a href="../ww/lazyc2_link.py#L56-L59">ww/lazyc2_link.py::_is_sealed</a>
- <a href="../ww/lazyc2_link.py#L60-L90">ww/lazyc2_link.py::_load_payload_rat_key</a>
- <a href="../ww/lazyc2_link.py#L91-L114">ww/lazyc2_link.py::load_rat_key</a>
- <a href="../ww/lazyc2_link.py#L115-L127">ww/lazyc2_link.py::_local_ips</a>
- <a href="../ww/lazyc2_link.py">ww/lazyc2_link.py::LazyC2Link</a>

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
