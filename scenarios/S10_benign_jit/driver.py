#!/usr/bin/env python3
"""Benign JIT-like workload for the negative corpus (profile N).

A real JIT runtime (browser, JVM, .NET) creates writable-executable code pages
and churns its heap. This driver does the same with no malicious intent, so
rules that fire on it are measuring false positives, not detection.
"""

import ctypes
import mmap
import os
import time

PAGE = mmap.PAGESIZE
code_page = mmap.mmap(
    -1,
    PAGE,
    prot=mmap.PROT_READ | mmap.PROT_WRITE | mmap.PROT_EXEC,
    flags=mmap.MAP_PRIVATE | mmap.MAP_ANONYMOUS,
)
code_page.write(b"\xb8\x2a\x00\x00\x00\xc3")  # mov eax, 42; ret
buf = ctypes.c_char.from_buffer(code_page)
jit_fn = ctypes.CFUNCTYPE(ctypes.c_int)(ctypes.addressof(buf))
assert jit_fn() == 42
blobs = [bytearray(os.urandom(4096)) for _ in range(128)]
time.sleep(1.2)
del blobs
del jit_fn
del buf
code_page.close()
