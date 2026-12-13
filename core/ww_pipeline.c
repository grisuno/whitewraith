#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif

#include "ww_pipeline.h"

#include <errno.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

#include "ww_io.h"

static int wait_child(pid_t pid, int *status)
{
    int st;
    while (waitpid(pid, &st, 0) < 0) {
        if (errno != EINTR)
            return -1;
    }
    *status = st;
    return 0;
}

static int run_tool(char *const argv[], int stdout_fd)
{
    pid_t pid = fork();
    int st = 0;
    if (pid < 0)
        return -1;
    if (pid == 0) {
        if (stdout_fd >= 0)
            dup2(stdout_fd, 1);
        execv(argv[0], argv);
        _exit(127);
    }
    if (wait_child(pid, &st) < 0)
        return -1;
    if (WIFEXITED(st))
        return WEXITSTATUS(st);
    return 128 + WTERMSIG(st);
}

static int run_ld(const char *ld, const char *fmt, int in_fd, int out_fd)
{
    char in[64], out[64];
    char *argv[8];
    int k = 0;
    snprintf(in, sizeof(in), "/proc/self/fd/%d", in_fd);
    snprintf(out, sizeof(out), "/proc/self/fd/%d", out_fd);
    argv[k++] = (char *)ld;
    argv[k++] = "-f";
    argv[k++] = (char *)fmt;
    argv[k++] = "-o";
    argv[k++] = out;
    argv[k++] = in;
    argv[k++] = NULL;
    return run_tool(argv, -1);
}

int ww_pipeline_compile(const uint8_t *src, size_t srclen, const char *minigcc,
                        const char *ld, struct ww_compile *out)
{
    int src_fd = -1, asm_fd = -1, cvm_fd = -1, elf_fd = -1;
    int rc = -1;

    memset(out, 0, sizeof(*out));
    src_fd = ww_memfd_new("ww-src");
    asm_fd = ww_memfd_new("ww-asm");
    cvm_fd = ww_memfd_new("ww-cvm");
    elf_fd = ww_memfd_new("ww-elf");
    if (src_fd < 0 || asm_fd < 0 || cvm_fd < 0 || elf_fd < 0)
        goto done;
    if (ww_write_all(src_fd, src, srclen) != 0)
        goto done;
    {
        char path[64];
        char *argv[3];
        snprintf(path, sizeof(path), "/proc/self/fd/%d", src_fd);
        argv[0] = (char *)minigcc;
        argv[1] = path;
        argv[2] = NULL;
        rc = run_tool(argv, asm_fd);
        if (rc)
            goto done;
    }
    rc = run_ld(ld, "cvm", asm_fd, cvm_fd);
    if (rc)
        goto done;
    rc = run_ld(ld, "elf", asm_fd, elf_fd);
    if (rc)
        goto done;
    out->src = ww_read_fd_all(src_fd, &out->src_len);
    out->asm_text = ww_read_fd_all(asm_fd, &out->asm_len);
    out->cvm = ww_read_fd_all(cvm_fd, &out->cvm_len);
    out->elf = ww_read_fd_all(elf_fd, &out->elf_len);
    rc = (out->src && out->asm_text && out->cvm && out->elf) ? 0 : -1;

done:
    if (src_fd >= 0)
        close(src_fd);
    if (asm_fd >= 0)
        close(asm_fd);
    if (cvm_fd >= 0)
        close(cvm_fd);
    if (elf_fd >= 0)
        close(elf_fd);
    if (rc)
        ww_compile_free(out);
    return rc;
}

void ww_compile_free(struct ww_compile *c)
{
    if (c->src) {
        memset(c->src, 0, c->src_len);
        free(c->src);
    }
    if (c->asm_text) {
        memset(c->asm_text, 0, c->asm_len);
        free(c->asm_text);
    }
    if (c->cvm) {
        memset(c->cvm, 0, c->cvm_len);
        free(c->cvm);
    }
    if (c->elf) {
        memset(c->elf, 0, c->elf_len);
        free(c->elf);
    }
    memset(c, 0, sizeof(*c));
}
