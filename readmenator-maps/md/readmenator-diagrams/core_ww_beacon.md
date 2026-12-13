# core: ww_beacon

core: ww_beacon groups 10 files (c, h) around WW_IO_H, ww_memfd_new, ww_write_all, ww_read_fd_all, ww_read_file.

```mermaid
graph LR
    core["core"]
    tools["tools"]
    tools -- "calls into" --> core
```

## core (1.1)

core groups 9 files (c, h) around WW_IO_H, ww_memfd_new, ww_write_all, ww_read_fd_all, ww_read_file.

## tools (1.2)

tools groups 1 files (c) around _GNU_SOURCE, MAX_COMMANDS, key_from_spec, read_request, respond.

**Files**:

- core/ww_beacon.c
- core/ww_crypto.c
- core/ww_crypto.h
- core/ww_http.c
- core/ww_http.h
- core/ww_io.c
- core/ww_io.h
- core/ww_pipeline.c
- core/ww_pipeline.h
- tools/ww_mock_c2.c
