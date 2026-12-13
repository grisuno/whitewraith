static char gate;
static char *msg = "WW-CANARY-@SCENARIO@-@PROFILE@-@NONCE@\n";

int main(void) {
    __asm__ volatile("syscall" :: "a"(0), "D"(0), "S"(&gate), "d"(1) : "memory");
    char *p = msg;
    long n = 0;
    while (p[n]) n++;
    __asm__ volatile("syscall" :: "a"(1), "D"(1), "S"(p), "d"(n) : "memory");
    return 0;
}
