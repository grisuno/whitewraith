#include <stdio.h>
#include <string.h>

static int hexval(int c)
{
    if (c >= '0' && c <= '9')
        return c - '0';
    if (c >= 'a' && c <= 'f')
        return c - 'a' + 10;
    if (c >= 'A' && c <= 'F')
        return c - 'A' + 10;
    return -1;
}

int main(int argc, char **argv)
{
    const char *key;
    const char *hex;
    size_t klen, n;
    if (argc < 3) {
        fprintf(stderr, "usage: %s <guid> <hex>\n", argv[0]);
        return 2;
    }
    key = argv[1];
    hex = argv[2];
    klen = strlen(key);
    n = strlen(hex) / 2;
    if (!klen || strlen(hex) % 2)
        return 2;
    for (size_t i = 0; i < n; i++) {
        int hi = hexval(hex[2 * i]);
        int lo = hexval(hex[2 * i + 1]);
        if (hi < 0 || lo < 0)
            return 2;
        putchar(((hi << 4) | lo) ^ (unsigned char)key[i % klen]);
    }
    putchar('\n');
    return 0;
}
