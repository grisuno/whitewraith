rule WW_Canary
{
    meta:
        author = "WhiteWraith"
        scope = "any"
        usage = "contract ground truth: must fire on every WhiteWraith artifact and memory dump"
    strings:
        $c = "WW-CANARY-" ascii
    condition:
        $c
}
