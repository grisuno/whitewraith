#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif

#include "ww_http.h"

#include <netdb.h>
#include <netinet/in.h>
#include <openssl/ssl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

#include "ww_crypto.h"

struct url {
    char scheme[8];
    char host[256];
    char port[8];
    char path[1024];
};

static int parse_url(const char *u, struct url *out)
{
    const char *p = strstr(u, "://");
    const char *rest, *slash, *colon;
    size_t n;
    if (!p)
        return -1;
    n = (size_t)(p - u);
    if (n >= sizeof(out->scheme))
        n = sizeof(out->scheme) - 1;
    memcpy(out->scheme, u, n);
    out->scheme[n] = 0;
    rest = p + 3;
    slash = strchr(rest, '/');
    snprintf(out->path, sizeof(out->path), "%s", slash ? slash : "/");
    n = slash ? (size_t)(slash - rest) : strlen(rest);
    {
        char hp[256];
        char *hostp = hp;
        const char *portp = NULL;
        if (n >= sizeof(hp))
            n = sizeof(hp) - 1;
        memcpy(hp, rest, n);
        hp[n] = 0;
        if (hp[0] == '[') {
            char *close = strchr(hp, ']');
            if (!close)
                return -1;
            *close = 0;
            hostp = hp + 1;
            if (close[1] == ':')
                portp = close + 2;
            else if (close[1] != 0)
                return -1;
        } else {
            colon = strrchr(hp, ':');
            if (colon && colon == strchr(hp, ':')) {
                *((char *)colon) = 0;
                portp = colon + 1;
            }
        }
        if (portp && *portp)
            snprintf(out->port, sizeof(out->port), "%s", portp);
        else
            snprintf(out->port, sizeof(out->port), "%s",
                     !strcmp(out->scheme, "https") ? "443" : "80");
        snprintf(out->host, sizeof(out->host), "%s", hostp);
    }
    return 0;
}

static int tcp_connect(const char *host, const char *port)
{
    struct addrinfo hints, *res = NULL, *rp;
    int fd = -1;
    memset(&hints, 0, sizeof(hints));
    hints.ai_family = AF_UNSPEC;
    hints.ai_socktype = SOCK_STREAM;
    if (getaddrinfo(host, port, &hints, &res) != 0)
        return -1;
    for (rp = res; rp; rp = rp->ai_next) {
        fd = socket(rp->ai_family, rp->ai_socktype, rp->ai_protocol);
        if (fd < 0)
            continue;
        if (connect(fd, rp->ai_addr, rp->ai_addrlen) == 0)
            break;
        close(fd);
        fd = -1;
    }
    freeaddrinfo(res);
    return fd;
}

static int io_write(SSL *ssl, int fd, const uint8_t *buf, size_t len)
{
    if (ssl)
        return SSL_write(ssl, buf, (int)len) > 0 ? 0 : -1;
    size_t off = 0;
    while (off < len) {
        ssize_t n = send(fd, buf + off, len - off, MSG_NOSIGNAL);
        if (n <= 0)
            return -1;
        off += (size_t)n;
    }
    return 0;
}

static ssize_t io_read(SSL *ssl, int fd, uint8_t *buf, size_t len)
{
    if (ssl)
        return (ssize_t)SSL_read(ssl, buf, (int)len);
    return recv(fd, buf, len, 0);
}

int ww_http_request(const char *url_str, const char *method, const uint8_t *body,
                    size_t blen, const char *rat_key, int verify_tls,
                    struct ww_http_resp *out)
{
    struct url u;
    int fd, rc = -1;
    SSL_CTX *ctx = NULL;
    SSL *ssl = NULL;
    char header[2048];
    int hlen;
    uint8_t *raw = NULL;
    size_t rawlen = 0, rawcap = 0;
    uint8_t *sep;
    size_t hdr_len;

    memset(out, 0, sizeof(*out));
    if (parse_url(url_str, &u) != 0)
        return -1;
    fd = tcp_connect(u.host, u.port);
    if (fd < 0)
        return -1;
    if (!strcmp(u.scheme, "https")) {
        ctx = SSL_CTX_new(TLS_client_method());
        if (!ctx)
            goto done;
        if (verify_tls) {
            SSL_CTX_set_verify(ctx, SSL_VERIFY_PEER, NULL);
            SSL_CTX_set_default_verify_paths(ctx);
        } else {
            SSL_CTX_set_verify(ctx, SSL_VERIFY_NONE, NULL);
        }
        ssl = SSL_new(ctx);
        if (!ssl)
            goto done;
        SSL_set_fd(ssl, fd);
        SSL_set_tlsext_host_name(ssl, u.host);
        if (SSL_connect(ssl) != 1)
            goto done;
    }
    hlen = snprintf(header, sizeof(header),
                    "%s %s HTTP/1.1\r\nHost: %s\r\nConnection: close\r\n"
                    "User-Agent: Mozilla/5.0\r\nContent-Type: application/octet-stream\r\n"
                    "Content-Length: %zu\r\n",
                    method, u.path, u.host, blen);
    if (hlen < 0 || (size_t)hlen >= sizeof(header))
        goto done;
    if (rat_key) {
        char hexsig[65];
        int n;
        if (ww_hmac_sha256_hex(rat_key, body, blen, hexsig, sizeof(hexsig)) != 0)
            goto done;
        n = snprintf(header + hlen, sizeof(header) - (size_t)hlen, "X-Signature: %s\r\n",
                     hexsig);
        if (n < 0 || (size_t)n >= sizeof(header) - (size_t)hlen)
            goto done;
        hlen += n;
    }
    {
        int n = snprintf(header + hlen, sizeof(header) - (size_t)hlen, "\r\n");
        if (n < 0 || (size_t)n >= sizeof(header) - (size_t)hlen)
            goto done;
        hlen += n;
    }
    if (io_write(ssl, fd, (const uint8_t *)header, (size_t)hlen) != 0)
        goto done;
    if (blen && io_write(ssl, fd, body, blen) != 0)
        goto done;
    for (;;) {
        uint8_t chunk[8192];
        ssize_t n = io_read(ssl, fd, chunk, sizeof(chunk));
        if (n <= 0)
            break;
        if (rawlen + (size_t)n > rawcap) {
            uint8_t *nr;
            rawcap = (rawlen + (size_t)n) * 2;
            nr = realloc(raw, rawcap);
            if (!nr)
                goto done;
            raw = nr;
        }
        memcpy(raw + rawlen, chunk, (size_t)n);
        rawlen += (size_t)n;
    }
    sep = raw ? memmem(raw, rawlen, "\r\n\r\n", 4) : NULL;
    if (!sep)
        goto done;
    hdr_len = (size_t)(sep - raw) + 4;
    {
        char status_line[64];
        size_t sl = 0;
        while (sl < sizeof(status_line) - 1 && sl < hdr_len &&
               raw[sl] != '\r' && raw[sl] != '\n') {
            status_line[sl] = (char)raw[sl];
            sl++;
        }
        status_line[sl] = 0;
        if (sscanf(status_line, "HTTP/%*s %d", &out->status) != 1)
            goto done;
    }
    {
        size_t bodylen = rawlen - hdr_len;
        out->body = malloc(bodylen ? bodylen : 1);
        if (!out->body)
            goto done;
        memcpy(out->body, raw + hdr_len, bodylen);
        out->len = bodylen;
    }
    rc = 0;
done:
    if (ssl) {
        SSL_shutdown(ssl);
        SSL_free(ssl);
    }
    if (ctx)
        SSL_CTX_free(ctx);
    if (fd >= 0)
        close(fd);
    free(raw);
    return rc;
}
