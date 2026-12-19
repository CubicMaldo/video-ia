$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
try { [void][Console]::In.ReadToEnd() } catch {}

$SuiteRoot = Split-Path -Parent $PSScriptRoot
$refsDir = Join-Path $SuiteRoot 'references'
$refCount = @(Get-ChildItem -LiteralPath $refsDir -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Extension -in @('.png', '.jpg', '.jpeg', '.webp', '.mp4') }).Count

$msg = "Agency Video Suite activa. Via principal: estructura de carpetas (tools\new-episode.ps1 -> SCRIPT -> motion con agency-kit -> cues.json -> tools\render-episode.ps1). ArtCraft por MCP = piloto, solo si se pide."
if ($refCount -lt 2) {
    $msg += " Pendiente: references/ tiene $refCount archivo(s) visual(es); pide 2-3 referencias reales antes de fijar tokens."
}

$payload = @{ injectSteps = @(@{ systemMessage = @{ systemMessage = $msg } }) }
Write-Output ($payload | ConvertTo-Json -Compress -Depth 6)
