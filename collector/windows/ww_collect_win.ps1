param(
    [string]$OutDir = ".\artifacts\windows",
    [int]$WindowSeconds = 60
)

$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$stamp = (Get-Date).ToUniversalTime().ToString("yyyyMMddTHHmmssZ")
$out = Join-Path $OutDir "telemetry_$stamp.json"

$sysmonLog = "Microsoft-Windows-Sysmon/Operational"
$ids = 1, 7, 8, 10, 11, 22, 23, 26
$since = (Get-Date).AddSeconds(-$WindowSeconds)

$events = @()
if (Get-WinEvent -ListLog $sysmonLog -ErrorAction SilentlyContinue) {
    $filter = @{
        LogName   = $sysmonLog
        StartTime = $since
        Id        = $ids
    }
    foreach ($ev in (Get-WinEvent -FilterHashtable $filter -ErrorAction SilentlyContinue)) {
        $events += [ordered]@{
            time = $ev.TimeCreated.ToUniversalTime().ToString("o")
            id   = $ev.Id
            data = ($ev.Properties | ForEach-Object { $_.Value }) -join " | "
        }
    }
}

$defender = @()
try {
    $defender = Get-MpThreatDetection -ErrorAction SilentlyContinue | ForEach-Object {
        [ordered]@{ time = $_.InitialDetectionTime; threat = $_.ThreatID; resources = ($_.Resources -join ";") }
    }
} catch { }

$doc = [ordered]@{
    schema        = "whitewraith.windows-telemetry/v0"
    collected_at  = (Get-Date).ToUniversalTime().ToString("o")
    window_seconds = $WindowSeconds
    sysmon        = $events
    defender      = $defender
    amsi_note     = "AMSI events are observed via the Microsoft-Windows-AMSI ETW provider; never patched."
}
$doc | ConvertTo-Json -Depth 6 | Set-Content -Path $out -Encoding UTF8
Write-Output $out
