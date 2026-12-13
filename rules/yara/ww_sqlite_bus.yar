rule WW_SQLiteBus
{
    meta:
        author = "WhiteWraith"
        scope = "artifact"
        usage = "local SQLite database used as the News/Market/Trade task bus"
    strings:
        $hdr = "SQLite format 3" ascii
        $t1 = "News" ascii
        $t2 = "Market" ascii
        $t3 = "Trade" ascii
    condition:
        $hdr at 0 and all of ($t*)
}
