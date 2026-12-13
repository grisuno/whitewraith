#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif

#include <arpa/inet.h>
#include <netinet/in.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

#include "ww_crypto.h"

#define MAX_COMMANDS 32

static uint8_t g_key[32];
static const char *g_rat;
static const char *g_commands[MAX_COMMANDS];
static int g_ncommands;
static int g_served;

static int key_from_spec(const char *spec, uint8_t key[32])
{
    size_t len = strlen(spec);
    if (len == 64) {
        for (int i = 0; i < 32; i++) {
            unsigned v;
            if (sscanf(spec + i * 2, "%2x", &v) != 1)
                return -1;
            key[i] = (uint8_t)v;
        }
        return 0;
    }
    return ww_key_load(spec, key);
}

static int read_request(int fd, char *method, size_t mlen, char *path, size_t plen,
                        uint8_t **body, size_t *blen, char *sig, size_t siglen)
{
    char buf[65536];
    size_t used = 0;
    ssize_t n;
    char *sep, *cl, *sg;
    size_t content_len = 0;
    *body = NULL;
    *blen = 0;
    sig[0] = 0;
    buf[0] = 0;
    while ((sep = memmem(buf, used, "\r\n\r\n", 4)) == NULL && used < sizeof(buf) - 1) {
        n = recv(fd, buf + used, sizeof(buf) - 1 - used, 0);
        if (n <= 0)
            return -1;
        used += (size_t)n;
        buf[used] = 0;
    }
    if (!sep)
        return -1;
    if (sscanf(buf, "%15s %1023s", method, path) != 2)
        return -1;
    (void)mlen;
    (void)plen;
    sg = strcasestr(buf, "X-Signature:");
    if (sg) {
        size_t k = 0;
        sg += 12;
        while (*sg == ' ')
            sg++;
        while (*sg && *sg != '\r' && *sg != '\n' && k + 1 < siglen)
            sig[k++] = *sg++;
        sig[k] = 0;
    }
    cl = strcasestr(buf, "Content-Length:");
    if (cl)
        content_len = strtoul(cl + 15, NULL, 10);
    {
        size_t hdr = (size_t)(sep - buf) + 4;
        size_t have = used - hdr;
        uint8_t *b = malloc(content_len ? content_len : 1);
        if (!b)
            return -1;
        if (have)
            memcpy(b, buf + hdr, have < content_len ? have : content_len);
        while (have < content_len) {
            n = recv(fd, b + have, content_len - have, 0);
            if (n <= 0) {
                free(b);
                return -1;
            }
            have += (size_t)n;
        }
        *body = b;
        *blen = content_len;
    }
    return 0;
}

static void respond(int fd, int code, const char *body, size_t blen)
{
    char hdr[256];
    int n = snprintf(hdr, sizeof(hdr),
                     "HTTP/1.1 %d %s\r\nContent-Length: %zu\r\nConnection: close\r\n\r\n", code,
                     code == 200 ? "OK" : "ERR", blen);
    send(fd, hdr, (size_t)n, 0);
    if (blen)
        send(fd, body, blen, 0);
}

int main(int argc, char **argv)
{
    int port = 0;
    const char *key_spec = NULL;
    int srv, one = 1;
    struct sockaddr_in addr;
    socklen_t alen = sizeof(addr);
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--port") && i + 1 < argc)
            port = atoi(argv[++i]);
        else if (!strcmp(argv[i], "--key") && i + 1 < argc)
            key_spec = argv[++i];
        else if (!strcmp(argv[i], "--rat-key") && i + 1 < argc)
            g_rat = argv[++i];
        else if (!strcmp(argv[i], "--command") && i + 1 < argc && g_ncommands < MAX_COMMANDS)
            g_commands[g_ncommands++] = argv[++i];
    }
    if (!key_spec || key_from_spec(key_spec, g_key) != 0) {
        fprintf(stderr, "usage: %s --port N --key HEX|FILE [--rat-key K] [--command CMD]...\n",
                argv[0]);
        return 2;
    }
    srv = socket(AF_INET, SOCK_STREAM, 0);
    setsockopt(srv, SOL_SOCKET, SO_REUSEADDR, &one, sizeof(one));
    memset(&addr, 0, sizeof(addr));
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    addr.sin_port = htons((uint16_t)port);
    if (bind(srv, (struct sockaddr *)&addr, sizeof(addr)) != 0 || listen(srv, 8) != 0) {
        fprintf(stderr, "ww_mock_c2: bind/listen failed\n");
        return 2;
    }
    getsockname(srv, (struct sockaddr *)&addr, &alen);
    printf("PORT %d\n", ntohs(addr.sin_port));
    fflush(stdout);
    for (;;) {
        int fd = accept(srv, NULL, NULL);
        char method[16], path[1024], sig[128];
        uint8_t *body = NULL;
        size_t blen = 0;
        if (fd < 0)
            continue;
        if (read_request(fd, method, sizeof(method), path, sizeof(path), &body, &blen, sig,
                         sizeof(sig)) == 0) {
            int sig_ok = 1;
            if (g_rat) {
                char want[65];
                ww_hmac_sha256_hex(g_rat, body, blen, want, sizeof(want));
                sig_ok = !strcmp(want, sig);
            }
            if (!sig_ok) {
                respond(fd, 403, "bad signature", 13);
            } else if (!strcmp(method, "GET") && strstr(path, "/command/")) {
                char *enc = NULL;
                if (g_served < g_ncommands) {
                    const char *c = g_commands[g_served++];
                    enc = ww_envelope_encrypt(g_key, (const uint8_t *)c, strlen(c));
                }
                respond(fd, 200, enc ? enc : "", enc ? strlen(enc) : 0);
                free(enc);
            } else if (!strcmp(method, "POST") && strstr(path, "/command/")) {
                char *b64 = malloc(blen + 1);
                size_t plen = 0;
                uint8_t *plain;
                memcpy(b64, body, blen);
                b64[blen] = 0;
                plain = ww_envelope_decrypt(g_key, b64, &plen);
                free(b64);
                if (plain) {
                    printf("REPORT %.*s\n", (int)plen, (char *)plain);
                    fflush(stdout);
                    free(plain);
                    respond(fd, 200, "ok", 2);
                } else {
                    respond(fd, 400, "bad", 3);
                }
            } else if (!strcmp(method, "GET") && strstr(path, "/bof.o")) {
                static const char blob[] = "\\177ELF\\002\\001\\001\\000WW-CANARY-BOF-feed0001";
                respond(fd, 200, blob, sizeof(blob) - 1);
            } else {
                respond(fd, 404, "no", 2);
            }
        }
        free(body);
        close(fd);
    }
}
