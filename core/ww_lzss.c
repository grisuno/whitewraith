#include "ww_lzss.h"

#include <string.h>

#define EI 11
#define EJ 4
#define P 1
#define N (1 << EI)
#define F ((1 << EJ) + P)

typedef struct {
    uint8_t *out;
    size_t cap;
    size_t len;
    int bitbuf;
    int bitmask;
    int overflow;
} bitw;

static void bw_bit(bitw *w, int one)
{
    if (one)
        w->bitbuf |= w->bitmask;
    w->bitmask >>= 1;
    if (w->bitmask == 0) {
        if (w->len < w->cap)
            w->out[w->len++] = (uint8_t)w->bitbuf;
        else
            w->overflow = 1;
        w->bitbuf = 0;
        w->bitmask = 128;
    }
}

static void bw_flush(bitw *w)
{
    if (w->bitmask != 128) {
        if (w->len < w->cap)
            w->out[w->len++] = (uint8_t)w->bitbuf;
        else
            w->overflow = 1;
        w->bitbuf = 0;
        w->bitmask = 128;
    }
}

size_t ww_lzss_encode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)
{
    uint8_t buffer[N * 2];
    bitw w = {out, outcap, 0, 0, 128, 0};
    size_t pos = 0;
    int i, j, f1, x, y, r, s, bufferend, c;

    for (i = 0; i < N - F; i++)
        buffer[i] = ' ';
    for (i = N - F; i < N * 2; i++) {
        if (pos < inlen)
            buffer[i] = in[pos++];
        else
            break;
    }
    bufferend = i;
    r = N - F;
    s = 0;
    while (r < bufferend) {
        f1 = (F <= bufferend - r) ? F : bufferend - r;
        x = 0;
        y = 1;
        c = buffer[r];
        for (i = r - 1; i >= s; i--) {
            if (buffer[i] == c) {
                for (j = 1; j < f1; j++)
                    if (buffer[i + j] != buffer[r + j])
                        break;
                if (j > y) {
                    x = i;
                    y = j;
                }
            }
        }
        if (y <= P) {
            int mask;
            bw_bit(&w, 1);
            for (mask = 256; mask >>= 1;)
                bw_bit(&w, c & mask);
        } else {
            int mask;
            bw_bit(&w, 0);
            for (mask = N; mask >>= 1;)
                bw_bit(&w, x & mask);
            for (mask = (1 << EJ); mask >>= 1;)
                bw_bit(&w, (y - 2) & mask);
        }
        r += y;
        s += y;
        if (r >= N * 2 - F) {
            for (i = 0; i < N; i++)
                buffer[i] = buffer[i + N];
            bufferend -= N;
            r -= N;
            s -= N;
            while (bufferend < N * 2) {
                if (pos < inlen)
                    buffer[bufferend++] = in[pos++];
                else
                    break;
            }
        }
    }
    bw_flush(&w);
    return w.overflow ? 0 : w.len;
}

typedef struct {
    const uint8_t *in;
    size_t len;
    size_t pos;
    int buf;
    int mask;
} bitr;

static int br_bit(bitr *r, int n)
{
    int i, x = 0;
    for (i = 0; i < n; i++) {
        if (r->mask == 0) {
            if (r->pos >= r->len)
                return -1;
            r->buf = r->in[r->pos++];
            r->mask = 128;
        }
        x <<= 1;
        if (r->buf & r->mask)
            x++;
        r->mask >>= 1;
    }
    return x;
}

static uint8_t g_decode_window[N];

void ww_lzss_scrub(void)
{
    memset(g_decode_window, 0, sizeof(g_decode_window));
}

size_t ww_lzss_decode(const uint8_t *in, size_t inlen, uint8_t *out, size_t outcap)
{
    uint8_t *buffer = g_decode_window;
    bitr br = {in, inlen, 0, 0, 0};
    size_t olen = 0;
    int i, r = N - F;

    for (i = 0; i < N - F; i++)
        buffer[i] = ' ';
    for (;;) {
        int flag = br_bit(&br, 1);
        if (flag < 0)
            break;
        if (flag) {
            int c = br_bit(&br, 8);
            if (c < 0)
                break;
            if (olen >= outcap)
                return 0;
            out[olen++] = (uint8_t)c;
            buffer[r++] = (uint8_t)c;
            r &= (N - 1);
        } else {
            int off = br_bit(&br, EI);
            int j;
            if (off < 0)
                break;
            j = br_bit(&br, EJ);
            if (j < 0)
                break;
            for (int k = 0; k <= j + 1; k++) {
                int c = buffer[(off + k) & (N - 1)];
                if (olen >= outcap)
                    return 0;
                out[olen++] = (uint8_t)c;
                buffer[r++] = (uint8_t)c;
                r &= (N - 1);
            }
        }
    }
    return olen;
}
