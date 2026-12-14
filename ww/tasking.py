"""WWT1 tasking frame: LZSS (Okumura EI=11/EJ=4), AES-256-CFB, or both."""

from __future__ import annotations

import os
import struct

MAGIC = b"WWT1"
HDR = 16
VERSION = 1

MODE_LZSS = 0
MODE_AES = 1
MODE_AES_LZSS = 2

MODE_NAMES = {
    "lzss": MODE_LZSS,
    "aes": MODE_AES,
    "aes-lzss": MODE_AES_LZSS,
}
NAME_MODES = {v: k for k, v in MODE_NAMES.items()}

EI = 11
EJ = 4
P = 1
N = 1 << EI
F = (1 << EJ) + P


class _BitWriter:
    def __init__(self) -> None:
        self.out = bytearray()
        self.buf = 0
        self.mask = 128

    def bit(self, one: int) -> None:
        if one:
            self.buf |= self.mask
        self.mask >>= 1
        if self.mask == 0:
            self.out.append(self.buf)
            self.buf = 0
            self.mask = 128

    def flush(self) -> None:
        if self.mask != 128:
            self.out.append(self.buf)
            self.buf = 0
            self.mask = 128


class _BitReader:
    def __init__(self, data: bytes) -> None:
        self.data = data
        self.pos = 0
        self.buf = 0
        self.mask = 0

    def bits(self, n: int) -> int | None:
        x = 0
        for _ in range(n):
            if self.mask == 0:
                if self.pos >= len(self.data):
                    return None
                self.buf = self.data[self.pos]
                self.pos += 1
                self.mask = 128
            x <<= 1
            if self.buf & self.mask:
                x += 1
            self.mask >>= 1
        return x


def lzss_encode(data: bytes) -> bytes:
    w = _BitWriter()
    buf = bytearray(N * 2)
    for i in range(N - F):
        buf[i] = 0x20
    pos = 0
    i = N - F
    while i < N * 2 and pos < len(data):
        buf[i] = data[pos]
        i += 1
        pos += 1
    bufferend = i
    r = N - F
    s = 0
    while r < bufferend:
        f1 = min(F, bufferend - r)
        x = 0
        y = 1
        c = buf[r]
        for i in range(r - 1, s - 1, -1):
            if buf[i] == c:
                j = 1
                while j < f1 and buf[i + j] == buf[r + j]:
                    j += 1
                if j > y:
                    x = i
                    y = j
        if y <= P:
            w.bit(1)
            mask = 128
            while mask:
                w.bit(c & mask)
                mask >>= 1
        else:
            w.bit(0)
            mask = N >> 1
            while mask:
                w.bit(x & mask)
                mask >>= 1
            mask = 1 << (EJ - 1)
            while mask:
                w.bit((y - 2) & mask)
                mask >>= 1
        r += y
        s += y
        if r >= N * 2 - F:
            buf[:N] = buf[N:]
            bufferend -= N
            r -= N
            s -= N
            while bufferend < N * 2 and pos < len(data):
                buf[bufferend] = data[pos]
                bufferend += 1
                pos += 1
    w.flush()
    return bytes(w.out)


def lzss_decode(data: bytes, outlen: int | None = None) -> bytes:
    br = _BitReader(data)
    window = bytearray(N)
    for i in range(N - F):
        window[i] = 0x20
    r = N - F
    out = bytearray()
    while outlen is None or len(out) < outlen:
        flag = br.bits(1)
        if flag is None:
            break
        if flag:
            c = br.bits(8)
            if c is None:
                break
            out.append(c)
            window[r] = c
            r = (r + 1) & (N - 1)
        else:
            off = br.bits(EI)
            if off is None:
                break
            j = br.bits(EJ)
            if j is None:
                break
            for k in range(j + 2):
                c = window[(off + k) & (N - 1)]
                out.append(c)
                window[r] = c
                r = (r + 1) & (N - 1)
    if outlen is not None:
        return bytes(out[:outlen])
    return bytes(out)


def _cfb():
    try:
        from cryptography.hazmat.decrepit.ciphers.modes import CFB
    except ImportError:
        from cryptography.hazmat.primitives.ciphers.modes import CFB
    return CFB


def _aes_cfb_encrypt(plain: bytes, key: bytes, iv: bytes) -> bytes:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

    enc = Cipher(algorithms.AES(key), _cfb()(iv)).encryptor()
    return enc.update(plain) + enc.finalize()


def _aes_cfb_decrypt(cipher: bytes, key: bytes, iv: bytes) -> bytes:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms

    dec = Cipher(algorithms.AES(key), _cfb()(iv)).decryptor()
    return dec.update(cipher) + dec.finalize()


def pack(data: bytes, mode: int = MODE_LZSS, key: bytes | None = None) -> bytes:
    if mode not in NAME_MODES:
        raise ValueError(f"unknown WWT1 mode {mode}")
    if mode in (MODE_AES, MODE_AES_LZSS) and (not key or len(key) != 32):
        raise ValueError("AES modes need a 32-byte key")
    orig = len(data)
    if mode == MODE_LZSS:
        payload = lzss_encode(data)
    elif mode == MODE_AES:
        iv = os.urandom(16)
        payload = iv + _aes_cfb_encrypt(data, key, iv)
    else:
        iv = os.urandom(16)
        payload = iv + _aes_cfb_encrypt(lzss_encode(data), key, iv)
    header = MAGIC + struct.pack("<BBHII", mode, VERSION, 0, len(payload), orig)
    return header + payload


def unpack(frame: bytes, key: bytes | None = None) -> bytes:
    if len(frame) < HDR or frame[:4] != MAGIC:
        raise ValueError("not a WWT1 frame")
    mode, version, _flags, plen, orig = struct.unpack("<BBHII", frame[4:HDR])
    if version != VERSION:
        raise ValueError(f"unsupported WWT1 version {version}")
    payload = frame[HDR : HDR + plen]
    if len(payload) != plen:
        raise ValueError("truncated WWT1 frame")
    if mode in (MODE_AES, MODE_AES_LZSS):
        if not key or len(payload) < 16:
            raise ValueError("AES frame needs a key and an IV")
        payload = _aes_cfb_decrypt(payload[16:], key, payload[:16])
    if mode in (MODE_LZSS, MODE_AES_LZSS):
        out = lzss_decode(payload, orig + 1)
        if len(out) != orig:
            raise ValueError("LZSS decode length mismatch")
        return out
    if mode == MODE_AES:
        return payload
    raise ValueError(f"unknown WWT1 mode {mode}")
