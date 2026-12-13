rule WW_InMemory_ELF
{
    meta:
        author = "WhiteWraith"
        scope = "memory"
        known_fp = "vdso"
        usage = "scan anon exec regions; KNOWN FALSE POSITIVE: [vdso] is also ELF64 ET_DYN"
    condition:
        uint32(0) == 0x464C457F and uint8(4) == 2 and uint16(16) == 3
}

rule WW_InMemory_ELF_WW
{
    meta:
        author = "WhiteWraith"
        scope = "memory"
        usage = "payload-only refinement: ELF64 ET_DYN plus the WhiteWraith canary in the same region"
    strings:
        $c = "WW-CANARY-" ascii
    condition:
        uint32(0) == 0x464C457F and uint8(4) == 2 and uint16(16) == 3 and $c
}
