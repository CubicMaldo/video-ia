$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

# Consumir stdin (contrato de hooks de Antigravity)
try { [void][Console]::In.ReadToEnd() } catch {}

$SuiteRoot = Split-Path -Parent $PSScriptRoot
$notes = New-Object System.Collections.Generic.List[string]

$refsDir = Join-Path $SuiteRoot 'references'
$refCount = @(Get-ChildItem -LiteralPath $refsDir -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Extension -in @('.png', '.jpg', '.jpeg', '.webp', '.mp4') }).Count
if ($refCount -lt 2) {
    $notes.Add("references/ tiene $refCount archivo(s) visual(es): pide 2-3 capturas reales de SpeedSilver antes de fijar paleta/HUDs.")
}

$blenderConfig = Join-Path $env:APPDATA 'Blender Foundation\Blender'
$hasMcprep = $false
if (Test-Path -LiteralPath $blenderConfig) {
    $hasMcprep = $null -ne (Get-ChildItem -LiteralPath $blenderConfig -Recurse -Directory -Filter '*mcprep*' -ErrorAction SilentlyContinue | Select-Object -First 1)
}
if (-not $hasMcprep) {
    $notes.Add("MCPrep no detectado en Blender; revisa docs/TOOLS.md para herramientas pendientes (Mineways/MCPrep/rigs/SFX).")
}

$msg = "Minecraft Video Suite activa (MCPs + Skills + Hooks, cero harness)."
if ($notes.Count -gt 0) {
    $msg += " Pendientes: " + ($notes -join ' ')
}

$payload = @{
    injectSteps = @(
        @{
            systemMessage = @{
                systemMessage = $msg
            }
        }
    )
}

Write-Output ($payload | ConvertTo-Json -Compress -Depth 6)
