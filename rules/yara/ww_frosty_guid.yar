rule WW_FrostyGUID
{
    meta:
        author = "WhiteWraith"
        scope = "artifact"
        usage = "FrostyStash-style component identity: page class names and GUID-keyed morph strings"
    strings:
        $p1 = "SMNetPage" ascii
        $p2 = "StockMarketViewPage" ascii
        $p3 = "SMEditorPage" ascii
        $g = /\{[0-9A-Fa-f-]+\}/ ascii
        $m = "morph=" ascii
    condition:
        (any of ($p*) and #g >= 2) or ($m and #g >= 2)
}
