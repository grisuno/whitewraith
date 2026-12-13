# Subsystem: tools

## tools/ww_mock_c2.c
- Layer: testing
- Language: c
- Symbols:
  - `key_from_spec` (function, line 24) `static int key_from_spec(const char *spec, uint8_t key[32])`
  - `read_request` (function, line 39) `static int read_request(int fd, char *method, size_t mlen, char *path, size_t plen,
             ...`
  - `respond` (function, line 99) `static void respond(int fd, int code, const char *body, size_t blen)`
  - `main` (function, line 110) `int main(int argc, char **argv)`
  - `_GNU_SOURCE` (macro, line 2) `#define _GNU_SOURCE`
  - `MAX_COMMANDS` (macro, line 16) `#define MAX_COMMANDS`
- Depends on: `core/ww_crypto.h`

## tools/ww_morph.c
- Layer: utility
- Language: c
- Symbols:
  - `hexval` (function, line 4) `static int hexval(int c)`
  - `main` (function, line 15) `int main(int argc, char **argv)`
