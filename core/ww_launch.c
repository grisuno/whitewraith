#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif

#include <ctype.h>
#include <elf.h>
#include <errno.h>
#include <fcntl.h>
#include <signal.h>
#include <stdarg.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <sys/syscall.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <time.h>
#include <unistd.h>

#include "ww_loader.h"
#include "ww_lzss.h"
#include "ww_tasking.h"

#define MAX_SEEN 4096
#define SAMPLE_SLEEP_US 5000
#define GATE_SAMPLES 30
#define GATE_MAX_ROUNDS 200
#define SAMPLE_BYTE_CAP (24u * 1024u * 1024u)
#define SCAN_WINDOW (1u << 20)
#define SCAN_WINDOWS 4
#define SCAN_TRIES 6
#define CANARY_PREFIX "WW-CANARY-"
#define CANARY_MAX 128

#if defined(__GLIBC__) && (__GLIBC__ < 2 || (__GLIBC__ == 2 && __GLIBC_MINOR__ < 34))
static int ww_execveat(int dirfd, const char *path, char *const argv[], char *const envp[],
                      int flags)
{
    return (int)syscall(SYS_execveat, dirfd, path, argv, envp, flags);
}
#else
#define ww_execveat execveat
#endif

struct opts {
    const char *tasking;
    const char *source;
    const char *key;
    const char *minigcc;
    const char *ld;
    const char *cvm;
    const char *profile;
    const char *c_mode;
    const char *events;
    const char *dump_dir;
    const char *pack;
    const char *unpack;
    const char *out;
    const char *bof;
    const char *bof_args;
    const char *emit;
    const char *canary_check;
    const char *sample_exec;
    int sample_ms;
    int compile_only;
};

static FILE *g_ev;
static const char *g_dump_dir;
static char g_canary[CANARY_MAX + 1];

static uint64_t now_ns(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000000000ull + (uint64_t)ts.tv_nsec;
}

static void ev(const char *fmt, ...)
{
    va_list ap;
    if (!g_ev)
        return;
    fprintf(g_ev, "{\"t_mono_ns\":%llu,", (unsigned long long)now_ns());
    va_start(ap, fmt);
    vfprintf(g_ev, fmt, ap);
    va_end(ap);
    fputc('}', g_ev);
    fputc('\n', g_ev);
    fflush(g_ev);
}

static const char *jesc(const char *s)
{
    static char bufs[4][4096];
    static unsigned idx;
    char *b = bufs[idx++ & 3];
    size_t k = 0;
    if (!s)
        s = "";
    for (; *s && k < sizeof(bufs[0]) - 8; s++) {
        unsigned char c = (unsigned char)*s;
        switch (c) {
        case '"':
            b[k++] = '\\';
            b[k++] = '"';
            break;
        case '\\':
            b[k++] = '\\';
            b[k++] = '\\';
            break;
        case '\n':
            b[k++] = '\\';
            b[k++] = 'n';
            break;
        case '\r':
            b[k++] = '\\';
            b[k++] = 'r';
            break;
        case '\t':
            b[k++] = '\\';
            b[k++] = 't';
            break;
        default:
            if (c < 0x20)
                k += (size_t)snprintf(b + k, 7, "\\u%04x", c);
            else
                b[k++] = (char)c;
        }
    }
    if (*s && k + 4 <= sizeof(bufs[0])) {
        b[k++] = '.';
        b[k++] = '.';
        b[k++] = '.';
    }
    b[k] = 0;
    return b;
}

static void die(const char *msg)
{
    fprintf(stderr, "ww_launch: %s: %s\n", msg, strerror(errno));
    exit(2);
}

static int memfd_new(const char *name)
{
    int fd = (int)syscall(SYS_memfd_create, name, 0);
    if (fd < 0)
        die("memfd_create");
    return fd;
}

static void write_all(int fd, const void *buf, size_t len)
{
    const uint8_t *p = buf;
    while (len) {
        ssize_t n = write(fd, p, len);
        if (n < 0) {
            if (errno == EINTR)
                continue;
            die("write");
        }
        p += n;
        len -= (size_t)n;
    }
}

static uint8_t *read_fd_all(int fd, size_t *out_len)
{
    struct stat st;
    size_t cap, len = 0;
    uint8_t *buf;
    if (fstat(fd, &st) != 0)
        die("fstat");
    cap = st.st_size > 0 ? (size_t)st.st_size : 4096;
    buf = malloc(cap ? cap : 1);
    if (!buf)
        die("malloc");
    for (;;) {
        ssize_t n;
        if (len == cap) {
            cap *= 2;
            buf = realloc(buf, cap);
            if (!buf)
                die("realloc");
        }
        n = pread(fd, buf + len, cap - len, (off_t)len);
        if (n < 0) {
            if (errno == EINTR)
                continue;
            die("pread");
        }
        if (n == 0)
            break;
        len += (size_t)n;
    }
    *out_len = len;
    return buf;
}

static uint8_t *read_file(const char *path, size_t *out_len)
{
    int fd = open(path, O_RDONLY);
    uint8_t *buf;
    if (fd < 0)
        die(path);
    buf = read_fd_all(fd, out_len);
    close(fd);
    return buf;
}

static int load_key(const char *path, uint8_t key[32])
{
    size_t len = 0;
    uint8_t *buf;
    int rc = -1;
    if (!path)
        return 0;
    buf = read_file(path, &len);
    if (len == 32) {
        memcpy(key, buf, 32);
        rc = 1;
    } else {
        char *hex = malloc(len + 1);
        if (hex) {
            char *s = hex;
            size_t hlen;
            memcpy(hex, buf, len);
            hex[len] = 0;
            while (*s == ' ' || *s == '\n' || *s == '\t' || *s == '\r')
                s++;
            hlen = strlen(s);
            while (hlen && (s[hlen - 1] == ' ' || s[hlen - 1] == '\n' || s[hlen - 1] == '\t' ||
                            s[hlen - 1] == '\r'))
                s[--hlen] = 0;
            if (hlen == 64) {
                rc = 1;
                for (int i = 0; i < 32; i++) {
                    unsigned v;
                    if (sscanf(s + i * 2, "%2x", &v) != 1) {
                        rc = -1;
                        break;
                    }
                    key[i] = (uint8_t)v;
                }
            }
            explicit_bzero(hex, len + 1);
            free(hex);
        }
    }
    explicit_bzero(buf, len);
    free(buf);
    return rc;
}

static int canary_seg(const char **p)
{
    const char *s = *p;
    while ((**p >= 'A' && **p <= 'Z') || (**p >= '0' && **p <= '9'))
        (*p)++;
    return *p > s;
}

static int canary_contract_ok(const char *t)
{
    const char *p = t;
    if (strncmp(p, CANARY_PREFIX, strlen(CANARY_PREFIX)) != 0)
        return 0;
    p += strlen(CANARY_PREFIX);
    if (!canary_seg(&p) || *p++ != '-' || !canary_seg(&p) || *p++ != '-')
        return 0;
    for (int i = 0; i < 8; i++)
        if (!((p[i] >= '0' && p[i] <= '9') || (p[i] >= 'a' && p[i] <= 'f')))
            return 0;
    p += 8;
    return *p == 0;
}

static void find_canary(const uint8_t *src, size_t len)
{
    const size_t plen = strlen(CANARY_PREFIX);
    int rejected = 0;
    g_canary[0] = 0;
    for (size_t i = 0; i + plen <= len; i++) {
        char cand[CANARY_MAX + 1];
        size_t n = 0;
        if (memcmp(src + i, CANARY_PREFIX, plen) != 0)
            continue;
        for (size_t j = i; j < len && n < CANARY_MAX; j++) {
            unsigned char c = src[j];
            if (!(c == '-' || isalnum(c)))
                break;
            cand[n++] = (char)c;
        }
        cand[n] = 0;
        if (canary_contract_ok(cand)) {
            memcpy(g_canary, cand, n + 1);
            return;
        }
        if (rejected < 8) {
            ev("\"type\":\"canary.rejected\",\"candidate\":\"%s\"", jesc(cand));
            rejected++;
        }
    }
}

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

static int run_tool(char *const argv[], int stdout_fd, const char *stage)
{
    pid_t pid = fork();
    int st = 0;
    if (pid < 0)
        die("fork");
    if (pid == 0) {
        if (stdout_fd >= 0)
            dup2(stdout_fd, 1);
        execv(argv[0], argv);
        _exit(127);
    }
    if (wait_child(pid, &st) < 0)
        die("waitpid");
    if (WIFEXITED(st))
        ev("\"type\":\"stage\",\"stage\":\"%s\",\"exit\":%d", stage, WEXITSTATUS(st));
    else
        ev("\"type\":\"stage\",\"stage\":\"%s\",\"signal\":%d", stage, WTERMSIG(st));
    return WIFEXITED(st) ? WEXITSTATUS(st) : 128;
}

static const char *backed_kind(const char *path)
{
    if (!path || !path[0] || path[0] == '[')
        return "anon";
    if (strncmp(path, "/memfd:", 7) == 0 || strstr(path, "(deleted)") != NULL)
        return "memfd";
    return "file";
}

struct seen {
    uintptr_t addr;
    int kind;
    int tries;
    char perms[8];
    char backed[8];
};

static int seen_region(struct seen *s, int *n, uintptr_t addr, const char *perms,
                       const char *backed)
{
    for (int i = 0; i < *n; i++)
        if (s[i].addr == addr && strcmp(s[i].perms, perms) == 0 &&
            strcmp(s[i].backed, backed) == 0)
            return 0;
    if (*n < MAX_SEEN) {
        s[*n].addr = addr;
        s[*n].kind = 0;
        snprintf(s[*n].perms, sizeof(s[*n].perms), "%s", perms);
        snprintf(s[*n].backed, sizeof(s[*n].backed), "%s", backed);
        (*n)++;
        return 1;
    }
    return 0;
}

static int seen_magic(struct seen *s, int *n, uintptr_t addr, int kind)
{
    for (int i = 0; i < *n; i++)
        if (s[i].addr == addr && s[i].kind == kind)
            return 0;
    if (*n < MAX_SEEN) {
        s[*n].addr = addr;
        s[*n].kind = kind;
        (*n)++;
        return 1;
    }
    return 0;
}

static int scan_should(struct seen *s, int *n, uintptr_t addr, int *done, size_t budget)
{
    if (budget == 0)
        return 0;
    for (int i = 0; i < *n; i++)
        if (s[i].addr == addr) {
            *done = s[i].kind;
            if (s[i].kind || s[i].tries >= SCAN_TRIES)
                return 0;
            s[i].tries++;
            return 1;
        }
    if (*n < MAX_SEEN) {
        s[*n].addr = addr;
        s[*n].kind = 0;
        s[*n].tries = 1;
        (*n)++;
        *done = 0;
        return 1;
    }
    return 0;
}

static void scan_mark_done(struct seen *s, int n, uintptr_t addr)
{
    for (int i = 0; i < n; i++)
        if (s[i].addr == addr) {
            s[i].kind = 1;
            return;
        }
}

static long memmem_find(const uint8_t *hay, size_t hlen, const uint8_t *needle, size_t nlen)
{
    size_t i;
    if (!nlen || hlen < nlen)
        return -1;
    for (i = 0; i + nlen <= hlen; i++)
        if (hay[i] == needle[0] && memcmp(hay + i, needle, nlen) == 0)
            return (long)i;
    return -1;
}

static void dump_mem(const char *tag, pid_t pid, uintptr_t addr, const uint8_t *buf, size_t len,
                     size_t off)
{
    char path[576];
    size_t start = off > 32768 ? off - 32768 : 0;
    size_t chunk = 65536;
    int fd;
    if (!g_dump_dir)
        return;
    if (start >= len)
        return;
    if (chunk > len - start)
        chunk = len - start;
    snprintf(path, sizeof(path), "%s/mem_%s_%d_%lx.bin", g_dump_dir, tag, (int)pid,
             (unsigned long)addr);
    fd = open(path, O_WRONLY | O_CREAT | O_TRUNC, 0644);
    if (fd < 0)
        return;
    write_all(fd, buf + start, chunk);
    close(fd);
}

static void scan_region(int memfd, pid_t pid, uintptr_t start, size_t len, const char *perms,
                        const char *backed, struct seen *can, struct seen *mag, int *n_can,
                        int *n_mag, struct seen *scan, int *n_scan, size_t *budget)
{
    const uint8_t cvm_magic[4] = {0x43, 0x56, 0x4d, 0x04};
    int done = 0;
    int nwin = len > SCAN_WINDOW ? SCAN_WINDOWS : 1;
    size_t step = nwin > 1 ? (len - SCAN_WINDOW) / (size_t)(nwin - 1) : 0;

    if (!scan_should(scan, n_scan, start, &done, *budget))
        return;
    for (int w = 0; w < nwin; w++) {
        size_t off = nwin == 1 ? 0 : (size_t)w * step;
        size_t chunk = len - off < SCAN_WINDOW ? len - off : SCAN_WINDOW;
        uint8_t *buf;
        ssize_t got;
        if (*budget == 0)
            return;
        if (chunk > *budget)
            chunk = *budget;
        if (!chunk)
            return;
        buf = malloc(chunk);
        if (!buf)
            return;
        got = pread(memfd, buf, chunk, (off_t)(start + off));
        if (got > 0) {
            long hit;
            *budget -= (size_t)got;
            hit = g_canary[0] ? memmem_find(buf, (size_t)got, (const uint8_t *)g_canary,
                                           strlen(g_canary))
                              : -1;
            if (hit >= 0 && seen_magic(can, n_can, start, 1)) {
                ev("\"type\":\"canary.hit\",\"pid\":%d,\"where\":\"mem:%s\",\"addr\":\"0x%lx\","
                   "\"perms\":\"%s\"",
                   (int)pid, backed, (unsigned long)start, perms);
                dump_mem("canary", pid, start, buf, (size_t)got, off + (size_t)hit);
                scan_mark_done(scan, *n_scan, start);
            }
            if (off == 0 && got >= 4 && memcmp(buf, "\x7f" "ELF", 4) == 0 &&
                seen_magic(mag, n_mag, start, 1)) {
                ev("\"type\":\"mem.magic\",\"pid\":%d,\"kind\":\"elf\",\"addr\":\"0x%lx\","
                   "\"perms\":\"%s\"",
                   (int)pid, (unsigned long)start, perms);
                dump_mem("elf", pid, start, buf, (size_t)got, 0);
                scan_mark_done(scan, *n_scan, start);
            }
            if (strcmp(backed, "anon") == 0) {
                long moff = memmem_find(buf, (size_t)got, cvm_magic, 4);
                if (moff >= 0 && seen_magic(mag, n_mag, start, 2)) {
                    ev("\"type\":\"mem.magic\",\"pid\":%d,\"kind\":\"cvm\",\"addr\":\"0x%lx\","
                       "\"perms\":\"%s\"",
                       (int)pid, (unsigned long)start, perms);
                    dump_mem("cvm", pid, start, buf, (size_t)got, off + (size_t)moff);
                    scan_mark_done(scan, *n_scan, start);
                }
            }
        }
        free(buf);
    }
}

static int proc_alive(pid_t pid)
{
    char path[64], buf[512];
    int fd;
    ssize_t n;
    char *p;
    snprintf(path, sizeof(path), "/proc/%d/stat", (int)pid);
    fd = open(path, O_RDONLY);
    if (fd < 0)
        return 0;
    n = read(fd, buf, sizeof(buf) - 1);
    close(fd);
    if (n <= 0)
        return 0;
    buf[n] = 0;
    p = strrchr(buf, ')');
    if (!p || !p[1])
        return 0;
    return p[2] != 'Z';
}

static int sample_child(pid_t pid, int expect_exec)
{
    static struct seen seen_reg[MAX_SEEN], seen_can[MAX_SEEN], seen_mag[MAX_SEEN],
        seen_scan[MAX_SEEN];
    static int n_reg, n_can, n_mag, n_scan;
    static pid_t degraded_pid;
    char path[64];
    FILE *maps;
    char line[512];
    int memfd = -1;
    size_t budget = SAMPLE_BYTE_CAP;
    char exelink[64], exebuf[512], selfbuf[512];
    ssize_t elen;

    if (!proc_alive(pid))
        return 0;
    snprintf(exelink, sizeof(exelink), "/proc/%d/exe", (int)pid);
    elen = readlink(exelink, exebuf, sizeof(exebuf) - 1);
    if (elen > 0)
        exebuf[elen] = 0;
    if (expect_exec) {
        ssize_t slen = readlink("/proc/self/exe", selfbuf, sizeof(selfbuf) - 1);
        if (slen > 0)
            selfbuf[slen] = 0;
        if (elen > 0 && strcmp(exebuf, selfbuf) == 0)
            return 0;
    }
    snprintf(path, sizeof(path), "/proc/%d/maps", (int)pid);
    maps = fopen(path, "r");
    if (!maps)
        return 0;
    snprintf(path, sizeof(path), "/proc/%d/mem", (int)pid);
    memfd = open(path, O_RDONLY);
    if (memfd < 0) {
        if ((errno == EACCES || errno == EPERM) && degraded_pid != pid) {
            degraded_pid = pid;
            ev("\"type\":\"sample.degraded\",\"pid\":%d,\"reason\":\"cannot read "
               "/proc/pid/mem\"",
               (int)pid);
        }
    }
    while (fgets(line, sizeof(line), maps)) {
        unsigned long start, end;
        char perms[8] = {0};
        char dev[16] = {0};
        unsigned long inode;
        unsigned int file_off;
        int pos;
        char *pname = NULL;
        char *p;
        size_t len;
        const char *backed;
        int readable;

        if (sscanf(line, "%lx-%lx %7s %x %15s %lu %n", &start, &end, perms, &file_off, dev,
                   &inode, &pos) < 6)
            continue;
        p = line + pos;
        while (*p == ' ')
            p++;
        if (*p)
            pname = p;
        if (pname) {
            size_t l = strlen(pname);
            while (l && (pname[l - 1] == '\n' || pname[l - 1] == ' '))
                pname[--l] = 0;
        }
        len = end - start;
        if (!len)
            continue;
        backed = backed_kind(pname);
        readable = perms[0] == 'r';
        if (perms[2] == 'x' ||
            (readable && (strcmp(backed, "anon") == 0 || strcmp(backed, "memfd") == 0)))
            if (seen_region(seen_reg, &n_reg, start, perms, backed))
                ev("\"type\":\"mem.region\",\"pid\":%d,\"addr\":\"0x%lx\",\"len\":%lu,"
                   "\"perms\":\"%s\",\"backed\":\"%s\",\"path\":\"%s\"",
                   (int)pid, start, (unsigned long)len, perms, backed,
                   jesc(pname ? pname : ""));
        if (memfd < 0 || !readable)
            continue;
        if (!(strcmp(backed, "anon") == 0 || strcmp(backed, "memfd") == 0 || perms[2] == 'x'))
            continue;
        scan_region(memfd, pid, start, len, perms, backed, seen_can, seen_mag, &n_can, &n_mag,
                    seen_scan, &n_scan, &budget);
    }
    if (memfd >= 0)
        close(memfd);
    fclose(maps);
    return 1;
}

static void wipe_canary(void)
{
    volatile char *p = g_canary;
    while (*p)
        *p++ = 0;
    ww_lzss_scrub();
}

static int run_bof(const struct opts *o)
{
    pid_t pid;
    int gate[2];
    int st = 0;
    char gatebuf;
    char *argv[19];
    int argc = 1;

    argv[0] = (char *)o->bof;
    if (o->bof_args) {
        char *tmp = strdup(o->bof_args);
        char *tok = strtok(tmp, " ");
        while (tok && argc < 18) {
            argv[argc++] = tok;
            tok = strtok(NULL, " ");
        }
    }
    argv[argc] = NULL;
    {
        size_t blen = 0;
        uint8_t *bimg = read_file(o->bof, &blen);
        find_canary(bimg, blen);
        memset(bimg, 0, blen);
        free(bimg);
        ev("\"type\":\"canary\",\"id\":\"%s\"", jesc(g_canary));
    }
    if (pipe(gate) != 0)
        die("pipe");
    pid = fork();
    if (pid < 0)
        die("fork");
    if (pid == 0) {
        struct ww_bof_ctx ctx;
        int rc;
        close(gate[1]);
        dup2(gate[0], 0);
        close(gate[0]);
        rc = ww_bof_load_file(o->bof, &ctx);
        if (rc < 0) {
            fprintf(stderr, "ww_launch: bof load failed (%d)\n", rc);
            _exit(3);
        }
        if (read(0, &gatebuf, 1) != 1) {
            ww_bof_release(&ctx);
            _exit(4);
        }
        rc = ww_bof_invoke(&ctx, argc, argv);
        ww_bof_release(&ctx);
        _exit(rc & 0xff);
    }
    close(gate[0]);
    ev("\"type\":\"profile\",\"profile\":\"BOF\",\"mode\":\"elf-rel\",\"pid\":%d", (int)pid);
    for (int i = 0; i < GATE_SAMPLES; i++) {
        sample_child(pid, 0);
        usleep(SAMPLE_SLEEP_US);
    }
    if (write(gate[1], "x", 1) < 0)
        ev("\"type\":\"gate.lost\",\"profile\":\"BOF\",\"errno\":%d", errno);
    close(gate[1]);
    for (;;) {
        pid_t r = waitpid(pid, &st, WNOHANG);
        if (r == pid)
            break;
        if (r < 0 && errno != EINTR)
            break;
        sample_child(pid, 0);
        usleep(SAMPLE_SLEEP_US);
    }
    if (WIFEXITED(st)) {
        ev("\"type\":\"profile.exit\",\"profile\":\"BOF\",\"exit\":%d", WEXITSTATUS(st));
        return WEXITSTATUS(st);
    }
    ev("\"type\":\"profile.exit\",\"profile\":\"BOF\",\"signal\":%d", WTERMSIG(st));
    return 128 + WTERMSIG(st);
}

static int spawn_profile(const struct opts *o, int cvm_fd, int elf_fd, pid_t *pid_out)
{
    int gate[2];
    pid_t pid;
    if (pipe(gate) != 0)
        die("pipe");
    pid = fork();
    if (pid < 0)
        die("fork");
    if (pid == 0) {
        char path[64];
        char *argv[4];
        close(gate[1]);
        dup2(gate[0], 0);
        close(gate[0]);
        snprintf(path, sizeof(path), "/proc/self/fd/%d", cvm_fd);
        if (strcmp(o->profile, "A") == 0) {
            argv[0] = (char *)o->cvm;
            argv[1] = path;
            argv[2] = NULL;
            execv(argv[0], argv);
        } else if (strcmp(o->profile, "B") == 0) {
            argv[0] = (char *)o->cvm;
            argv[1] = path;
            argv[2] = "--jit";
            argv[3] = NULL;
            execv(argv[0], argv);
        } else {
            if (strcmp(o->c_mode, "reflect") == 0) {
                uintptr_t entry = 0, sp = 0;
                int lrc = ww_elf_load(elf_fd, &entry, &sp);
                char g;
                wipe_canary();
                if (lrc < 0) {
                    ev("\"type\":\"reflect.error\",\"reason\":\"%s\"",
                       jesc(ww_elf_last_error()));
                    _exit(3);
                }
                if (read(0, &g, 1) != 1)
                    _exit(4);
                ww_elf_jump(entry, sp);
            }
            char p2[64];
            char *eargv[2];
            snprintf(p2, sizeof(p2), "/proc/self/fd/%d", elf_fd);
            eargv[0] = p2;
            eargv[1] = NULL;
            ww_execveat(elf_fd, "", eargv, NULL, AT_EMPTY_PATH);
        }
        _exit(127);
    }
    close(gate[0]);
    *pid_out = pid;
    return gate[1];
}

static int run_sample(const struct opts *o)
{
    pid_t pid;
    int st = 0;
    int ms = o->sample_ms > 0 ? o->sample_ms : 1000;
    pid = fork();
    if (pid < 0)
        die("fork");
    if (pid == 0) {
        char *sargv[2];
        sargv[0] = (char *)o->sample_exec;
        sargv[1] = NULL;
        execv(sargv[0], sargv);
        _exit(127);
    }
    ev("\"type\":\"profile\",\"profile\":\"N\",\"mode\":\"sample\",\"pid\":%d", (int)pid);
    for (int waited = 0; waited < ms && proc_alive(pid); waited += SAMPLE_SLEEP_US / 1000) {
        sample_child(pid, 0);
        usleep(SAMPLE_SLEEP_US);
    }
    if (wait_child(pid, &st) < 0)
        return 1;
    if (WIFEXITED(st)) {
        ev("\"type\":\"profile.exit\",\"profile\":\"N\",\"exit\":%d", WEXITSTATUS(st));
        return WEXITSTATUS(st);
    }
    ev("\"type\":\"profile.exit\",\"profile\":\"N\",\"signal\":%d", WTERMSIG(st));
    return 128 + WTERMSIG(st);
}

static int run_profile(const struct opts *o, int cvm_fd, int elf_fd)
{
    pid_t pid;
    int gate_w = spawn_profile(o, cvm_fd, elf_fd, &pid);
    int st = 0;
    int taken = 0;
    int expect_exec = strcmp(o->profile, "C") != 0 || strcmp(o->c_mode, "reflect") != 0;
    ev("\"type\":\"profile\",\"profile\":\"%s\",\"mode\":\"%s\",\"pid\":%d", o->profile,
       strcmp(o->profile, "C") == 0 ? o->c_mode
                                   : (strcmp(o->profile, "B") == 0 ? "jit" : "interp"),
       (int)pid);
    for (int i = 0; i < GATE_MAX_ROUNDS && taken < GATE_SAMPLES; i++) {
        if (sample_child(pid, expect_exec))
            taken++;
        usleep(SAMPLE_SLEEP_US);
    }
    {
        char x[2] = {'x', 'x'};
        size_t want = (strcmp(o->profile, "C") == 0 && strcmp(o->c_mode, "reflect") == 0) ? 2 : 1;
        if (write(gate_w, x, want) < 0)
            ev("\"type\":\"gate.lost\",\"profile\":\"%s\",\"errno\":%d", o->profile, errno);
    }
    close(gate_w);
    for (;;) {
        pid_t r = waitpid(pid, &st, WNOHANG);
        if (r == pid)
            break;
        if (r < 0) {
            if (errno == EINTR)
                continue;
            ev("\"type\":\"sample.error\",\"pid\":%d,\"errno\":%d", (int)pid, errno);
            break;
        }
        sample_child(pid, expect_exec);
        usleep(SAMPLE_SLEEP_US);
    }
    if (WIFEXITED(st)) {
        ev("\"type\":\"profile.exit\",\"profile\":\"%s\",\"exit\":%d", o->profile,
           WEXITSTATUS(st));
        return WEXITSTATUS(st);
    }
    ev("\"type\":\"profile.exit\",\"profile\":\"%s\",\"signal\":%d", o->profile, WTERMSIG(st));
    return 128 + WTERMSIG(st);
}

static void dump_artifact(const char *dir, const char *name, int fd)
{
    char path[576];
    size_t len = 0;
    uint8_t *buf;
    int out;
    if (!dir)
        return;
    if (mkdir(dir, 0755) != 0 && errno != EEXIST)
        die(dir);
    snprintf(path, sizeof(path), "%s/%s", dir, name);
    buf = read_fd_all(fd, &len);
    out = open(path, O_WRONLY | O_CREAT | O_TRUNC, 0644);
    if (out < 0)
        die(path);
    write_all(out, buf, len);
    close(out);
    ev("\"type\":\"artifact\",\"kind\":\"%s\",\"len\":%lu,\"path\":\"%s\"", name,
       (unsigned long)len, jesc(path));
    memset(buf, 0, len);
    free(buf);
}

static const char *env_or(const char *v, const char *name)
{
    if (v)
        return v;
    return getenv(name);
}

static void usage(const char *argv0)
{
    fprintf(stderr,
            "usage: %s (--tasking F | --source F) [--key F] --minigcc P --ld P --cvm P\n"
            "          [--profile A|B|C] [--c-mode exec|reflect] [--events F] [--dump-dir D]\n"
            "       %s --pack MODE --source F --out F [--key F]\n"
            "       %s --unpack F --out F [--key F]\n"
            "       %s --bof F [--bof-args \"a b\"] [--events F] [--dump-dir D]\n"
            "       %s --sample-exec F [--sample-ms N] [--events F] [--dump-dir D]\n"
            "       %s (--tasking F | --source F) --compile-only [--emit cvm|elf|asm|source]\n",
             argv0, argv0, argv0, argv0, argv0, argv0);
}

int main(int argc, char **argv)
{
    struct opts o;
    uint8_t key[32];
    int have_key;
    uint8_t *src;
    size_t srclen = 0;
    int src_fd, asm_fd, cvm_fd, elf_fd;
    int rc;

    signal(SIGPIPE, SIG_IGN);
    memset(&o, 0, sizeof(o));
    o.profile = "A";
    o.c_mode = "exec";
    for (int i = 1; i < argc; i++) {
        const char *flag = argv[i];
        const char *val;
        if (!strcmp(flag, "--pack") || !strcmp(flag, "--source") || !strcmp(flag, "--key") ||
            !strcmp(flag, "--minigcc") || !strcmp(flag, "--ld") || !strcmp(flag, "--cvm") ||
            !strcmp(flag, "--profile") || !strcmp(flag, "--c-mode") || !strcmp(flag, "--events") ||
            !strcmp(flag, "--dump-dir") || !strcmp(flag, "--tasking") || !strcmp(flag, "--out") ||
            !strcmp(flag, "--bof") || !strcmp(flag, "--bof-args") || !strcmp(flag, "--canary-check") ||
            !strcmp(flag, "--unpack") || !strcmp(flag, "--sample-exec") ||
            !strcmp(flag, "--sample-ms")) {
            if (i + 1 >= argc) {
                fprintf(stderr, "ww_launch: %s needs a value\n", flag);
                usage(argv[0]);
                return 2;
            }
            val = argv[++i];
            if (!strcmp(flag, "--pack"))
                o.pack = val;
            else if (!strcmp(flag, "--unpack"))
                o.unpack = val;
            else if (!strcmp(flag, "--source"))
                o.source = val;
            else if (!strcmp(flag, "--key"))
                o.key = val;
            else if (!strcmp(flag, "--minigcc"))
                o.minigcc = val;
            else if (!strcmp(flag, "--ld"))
                o.ld = val;
            else if (!strcmp(flag, "--cvm"))
                o.cvm = val;
            else if (!strcmp(flag, "--profile"))
                o.profile = val;
            else if (!strcmp(flag, "--c-mode"))
                o.c_mode = val;
            else if (!strcmp(flag, "--events"))
                o.events = val;
            else if (!strcmp(flag, "--dump-dir"))
                o.dump_dir = val;
            else if (!strcmp(flag, "--tasking"))
                o.tasking = val;
            else if (!strcmp(flag, "--out"))
                o.out = val;
            else if (!strcmp(flag, "--bof"))
                o.bof = val;
            else if (!strcmp(flag, "--bof-args"))
                o.bof_args = val;
            else if (!strcmp(flag, "--canary-check"))
                o.canary_check = val;
            else if (!strcmp(flag, "--sample-exec"))
                o.sample_exec = val;
            else if (!strcmp(flag, "--sample-ms"))
                o.sample_ms = atoi(val);
        } else if (!strcmp(flag, "--compile-only")) {
            o.compile_only = 1;
        } else if (!strcmp(flag, "--emit")) {
            if (i + 1 >= argc) {
                fprintf(stderr, "ww_launch: %s needs a value\n", flag);
                usage(argv[0]);
                return 2;
            }
            o.emit = argv[++i];
        } else {
            fprintf(stderr, "ww_launch: unknown option %s\n", flag);
            usage(argv[0]);
            return 2;
        }
    }
    if (strcmp(o.profile, "A") && strcmp(o.profile, "B") && strcmp(o.profile, "C")) {
        fprintf(stderr, "ww_launch: invalid profile %s\n", o.profile);
        return 2;
    }
    if (strcmp(o.c_mode, "exec") && strcmp(o.c_mode, "reflect")) {
        fprintf(stderr, "ww_launch: invalid c-mode %s\n", o.c_mode);
        return 2;
    }
    if (o.canary_check)
        return canary_contract_ok(o.canary_check) ? 0 : 1;
    g_dump_dir = o.dump_dir;
    if (o.dump_dir && mkdir(o.dump_dir, 0755) != 0 && errno != EEXIST)
        die(o.dump_dir);
    have_key = load_key(o.key, key);
    if (have_key < 0) {
        fprintf(stderr, "ww_launch: invalid key (need 32 raw bytes or 64 hex chars)\n");
        return 2;
    }
    o.minigcc = env_or(o.minigcc, "WW_MINIGCC");
    o.ld = env_or(o.ld, "WW_LD");
    o.cvm = env_or(o.cvm, "WW_CVM");
    if (o.bof) {
        if (o.events) {
            g_ev = fopen(o.events, "w");
            if (!g_ev)
                die(o.events);
        }
        rc = run_bof(&o);
        if (g_ev)
            fclose(g_ev);
        return rc;
    }
    if (o.unpack) {
        size_t flen = 0;
        ssize_t n;
        uint8_t *frame;
        uint8_t *outb;
        FILE *of;
        size_t cap = 16u * 1024u * 1024u;
        if (!o.out) {
            fprintf(stderr, "ww_launch: --unpack needs --out\n");
            return 2;
        }
        frame = read_file(o.unpack, &flen);
        outb = malloc(cap);
        if (!outb)
            die("malloc");
        n = ww_tasking_unpack(frame, flen, have_key ? key : NULL, outb, cap);
        explicit_bzero(frame, flen);
        free(frame);
        if (n < 0) {
            fprintf(stderr, "ww_launch: unpack failed\n");
            free(outb);
            return 2;
        }
        of = fopen(o.out, "wb");
        if (!of)
            die(o.out);
        fwrite(outb, 1, (size_t)n, of);
        fclose(of);
        explicit_bzero(outb, (size_t)n);
        free(outb);
        return 0;
    }
    if (o.sample_exec) {
        int rc2;
        if (o.events) {
            g_ev = fopen(o.events, "w");
            if (!g_ev)
                die(o.events);
        }
        rc2 = run_sample(&o);
        if (g_ev)
            fclose(g_ev);
        return rc2;
    }
    if (o.pack) {
        size_t flen = 0, cap, n;
        uint8_t *inb, *outb;
        int mode;
        FILE *of;
        if (!o.source || !o.out) {
            fprintf(stderr, "ww_launch: --pack needs --source and --out\n");
            return 2;
        }
        mode = atoi(o.pack);
        inb = read_file(o.source, &flen);
        cap = flen * 2 + 128;
        outb = malloc(cap);
        if (!outb)
            die("malloc");
        n = ww_tasking_pack((uint8_t)mode, inb, flen, have_key ? key : NULL, outb, cap);
        free(inb);
        if (!n) {
            fprintf(stderr, "ww_launch: pack failed\n");
            return 2;
        }
        of = fopen(o.out, "wb");
        if (!of)
            die(o.out);
        fwrite(outb, 1, n, of);
        fclose(of);
        free(outb);
        return 0;
    }
    if (!o.minigcc || !o.ld || (!o.compile_only && !o.cvm) || (!o.tasking && !o.source)) {
        usage(argv[0]);
        return 2;
    }
    if (o.events) {
        g_ev = fopen(o.events, "w");
        if (!g_ev)
            die(o.events);
    }
    if (o.tasking) {
        size_t flen = 0;
        ssize_t un;
        uint8_t *frame = read_file(o.tasking, &flen);
        unsigned fmode = flen > 4 ? frame[4] : 0;
        size_t cap = 16u * 1024u * 1024u;
        src = malloc(cap);
        if (!src)
            die("malloc");
        un = ww_tasking_unpack(frame, flen, have_key ? key : NULL, src, cap);
        memset(frame, 0, flen);
        free(frame);
        if (un < 0) {
            fprintf(stderr, "ww_launch: bad tasking frame\n");
            return 2;
        }
        srclen = (size_t)un;
        ev("\"type\":\"tasking\",\"mode\":\"%u\",\"len\":%lu", fmode, (unsigned long)srclen);
    } else {
        src = read_file(o.source, &srclen);
    }
    find_canary(src, srclen);
    ev("\"type\":\"canary\",\"id\":\"%s\"", jesc(g_canary));
    src_fd = memfd_new("ww-src");
    write_all(src_fd, src, srclen);
    memset(src, 0, srclen);
    free(src);
    asm_fd = memfd_new("ww-asm");
    cvm_fd = memfd_new("ww-cvm");
    elf_fd = memfd_new("ww-elf");

    {
        char path[64];
        char *targv[3];
        snprintf(path, sizeof(path), "/proc/self/fd/%d", src_fd);
        targv[0] = (char *)o.minigcc;
        targv[1] = path;
        targv[2] = NULL;
        rc = run_tool(targv, asm_fd, "minigcc");
    }
    if (rc != 0)
        return rc;
    {
        char in[64], out[64];
        char *full[8];
        int k = 0;
        snprintf(in, sizeof(in), "/proc/self/fd/%d", asm_fd);
        snprintf(out, sizeof(out), "/proc/self/fd/%d", cvm_fd);
        full[k++] = (char *)o.ld;
        full[k++] = "-f";
        full[k++] = "cvm";
        full[k++] = "-o";
        full[k++] = out;
        full[k++] = in;
        full[k++] = NULL;
        rc = run_tool(full, -1, "ld-cvm");
    }
    if (rc != 0)
        return rc;
    {
        char in[64], out[64];
        char *full[8];
        int k = 0;
        snprintf(in, sizeof(in), "/proc/self/fd/%d", asm_fd);
        snprintf(out, sizeof(out), "/proc/self/fd/%d", elf_fd);
        full[k++] = (char *)o.ld;
        full[k++] = "-f";
        full[k++] = "elf";
        full[k++] = "-o";
        full[k++] = out;
        full[k++] = in;
        full[k++] = NULL;
        rc = run_tool(full, -1, "ld-elf");
    }
    if (rc != 0)
        return rc;
    dump_artifact(o.dump_dir, "payload.c", src_fd);
    dump_artifact(o.dump_dir, "payload.s", asm_fd);
    dump_artifact(o.dump_dir, "payload.cvm", cvm_fd);
    dump_artifact(o.dump_dir, "payload.elf", elf_fd);
    if (o.compile_only) {
        int fd = cvm_fd;
        size_t len = 0;
        uint8_t *b;
        if (o.emit && !strcmp(o.emit, "elf"))
            fd = elf_fd;
        else if (o.emit && !strcmp(o.emit, "asm"))
            fd = asm_fd;
        else if (o.emit && !strcmp(o.emit, "source"))
            fd = src_fd;
        else if (o.emit && strcmp(o.emit, "cvm")) {
            fprintf(stderr, "ww_launch: unknown --emit kind %s\n", o.emit);
            return 2;
        }
        b = read_fd_all(fd, &len);
        write_all(1, b, len);
        memset(b, 0, len);
        free(b);
        return 0;
    }
    rc = run_profile(&o, cvm_fd, elf_fd);
    close(src_fd);
    close(asm_fd);
    close(cvm_fd);
    close(elf_fd);
    if (g_ev)
        fclose(g_ev);
    return rc;
}
