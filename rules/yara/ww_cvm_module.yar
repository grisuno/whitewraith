rule WW_CVM_Module
{
    meta:
        author = "WhiteWraith"
        scope = "memory"
        usage = "CVM v2 module resident in memory; magic 43 56 4D 04 (CVM\\x04)"
    strings:
        $m = { 43 56 4D 04 }
    condition:
        $m
}
