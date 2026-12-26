$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

# Consumir stdin (contrato de hooks de Antigravity)
try { [void][Console]::In.ReadToEnd() } catch {}

$SuiteRoot = Split-Path -Parent $PSScriptRoot
$SharedRoot = Join-Path (Split-Path -Parent $SuiteRoot) '_shared'
. (Join-Path $SharedRoot 'tools\paths.ps1')

$refsDir = Join-Path $SuiteRoot 'references'
$refCount = @(Get-ChildItem -LiteralPath $refsDir -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Extension -in @('.png', '.jpg', '.jpeg', '.webp', '.mp4') }).Count

$notes = New-Object System.Collections.Generic.List[string]
if ($refCount -lt 2) {
    $notes.Add("references/ tiene $refCount archivo(s) visual(es); pide 2-3 referencias reales antes de fijar estilo.")
}
$blenderExe = Resolve-BlenderExe
if (-not $blenderExe) {
    $notes.Add('Blender 4.5 no detectado; revisa tools/check-env.ps1.')
}

$msg = "Minecraft Video Suite activa (paridad Claude Code / Antigravity). Lee AGENTS.md, ../_shared/WORKFLOW.md (y solo el modulo de tu bloque en ../_shared/workflow/), docs/WORKFLOW.md, docs/PIEZAS.md y ../_shared/IMPECCABLE-VIDEO-FLOOR.md. Stack: Blender 4.5 (mc_world + mc_shots + look de trailer oficial) + ArtCraft (FilmCraft 9878 / EffectCraft 9877 / FigCraft 9879). Un bloque por subsesion limpia; pasa check_scene.py y qa-export antes de entregar."
if ($notes.Count -gt 0) {
    $msg += " Avisos: " + ($notes -join ' ')
} else {
    $msg += " Referencias visuales detectadas en references/: $refCount archivo(s)."
}

$payload = @{ injectSteps = @(@{ systemMessage = @{ systemMessage = $msg } }) }
Write-Output ($payload | ConvertTo-Json -Compress -Depth 6)
