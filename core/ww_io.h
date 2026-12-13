#ifndef WW_IO_H
#define WW_IO_H

#include <stddef.h>
#include <stdint.h>

int ww_memfd_new(const char *name);
int ww_write_all(int fd, const void *buf, size_t len);
uint8_t *ww_read_fd_all(int fd, size_t *out_len);
uint8_t *ww_read_file(const char *path, size_t *out_len);

#endif
