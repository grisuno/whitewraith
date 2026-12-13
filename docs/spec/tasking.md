# WWT1 tasking frame

The only tasking container. Binary, little-endian.

```
offset  size  field
0       4     magic "WWT1"
4       1     mode: 0=LZSS, 1=AES-256-CFB, 2=AES(LZSS)
5       1     version = 1
6       2     flags (0)
8       4     payload_len  (bytes after the 16-byte header)
12      4     orig_len     (plaintext length; LZSS output length for mode 2)
16      ...   payload
```

## Modes

| mode | payload | orig_len |
|---|---|---|
| 0 LZSS | Okumura LZSS stream (EI=11, EJ=4, P=1) | decompressed length |
| 1 AES | `IV(16) || AES-256-CFB(key, IV, plaintext)` | plaintext length |
| 2 AES(LZSS) | `IV(16) || AES-256-CFB(key, IV, lzss(plaintext))` | plaintext length |

- Key: 32 raw bytes (or 64 hex chars) from `--key` / `artifacts/keys/wwt1.key`.
- LZSS is bit-compatible with `CompressLoader/lzss.c` (Okumura reference).
  The stream has no internal magic or length - WWT1 supplies both.
- AES-CFB is CFB128, wire-compatible with lazyc2's envelope: raw `IV||ct`
  inside WWT1, `base64(IV||ct)` over HTTP (`ww/lazyc2_link.py`).

## Producers / consumers

- C: `core/ww_tasking.c` (`ww_tasking_pack/unpack`), CLI `ww_launch --pack`.
- Python: `ww/tasking.py`, CLI `bin/ww pack --mode lzss|aes|aes-lzss`.

## Detection

`sid1000001` matches `WWT1` at depth 4 in an HTTP body. In AES modes the
header stays plaintext (only the payload is encrypted), so the magic remains
a reliable - if trivially mutable - network signature. Obfuscated magic is a
future scenario, not implemented.
