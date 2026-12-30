param([string]$Terms, [int]$Seconds = 0)
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
Add-Type -AssemblyName UIAutomationClient,UIAutomationTypes
function Read-Results {
$windows = @(Get-Process msedge | Where-Object { $_.MainWindowHandle -and $_.MainWindowTitle -match 'Google Ads' })
if ($windows.Count -ne 1) { return }
$window = [Windows.Automation.AutomationElement]::FromHandle($windows[0].MainWindowHandle)
$condition = [Windows.Automation.PropertyCondition]::new([Windows.Automation.AutomationElement]::ControlTypeProperty,[Windows.Automation.ControlType]::Document)
$doc = $window.FindFirst([Windows.Automation.TreeScope]::Descendants,$condition)
if (!$doc -or $doc.Current.Name -notmatch 'Google Ads') { return }
$doc.FindAll([Windows.Automation.TreeScope]::Descendants,[Windows.Automation.Condition]::TrueCondition) | ForEach-Object {
    $name = $_.Current.Name
    if ($name -match '^(Google$|Vietnamese$|Vi.t Nam$|Ch.nh s.a ph.m vi ng.y,|Ch.n h.ng ".+?" .*do b.n cung c.p\.)') { $name }
}
}
$deadline = [DateTime]::UtcNow.AddSeconds($Seconds)
$requested = $Terms.Split(',')
$previous = ''
$ready = $Seconds -eq 0
do {
    try { $lines = @(Read-Results) } catch [Windows.Automation.ElementNotAvailableException] { $lines = @() }
    $names = @($lines | ForEach-Object { if ($_ -match '^Ch.n h.ng "([^"]+)"') { $Matches[1] } })
    if ($lines.Count -and !$names.Count) { $ready = $true }
    $result = $lines -join "`n"
    if ($ready -and $names.Count -and !@($names | Where-Object { $_ -notin $requested }).Count -and (!$Seconds -or $result -eq $previous)) {
        $lines
        exit 0
    }
    $previous = $result
    if ($Seconds) { Start-Sleep -Seconds 3 }
} while ([DateTime]::UtcNow -lt $deadline)
throw 'No matching result. Use --reuse on the correct tab or archive the Google CSV.'
