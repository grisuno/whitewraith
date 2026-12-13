#ifndef WW_HTTP_H
#define WW_HTTP_H

#include <stddef.h>
#include <stdint.h>

struct ww_http_resp {
    int status;
    uint8_t *body;
    size_t len;
};

int ww_http_request(const char *url, const char *method, const uint8_t *body, size_t blen,
                    const char *rat_key, int verify_tls, struct ww_http_resp *out);

#endif
