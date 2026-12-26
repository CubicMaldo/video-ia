$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
try { [void][Console]::In.ReadToEnd() } catch {}

$SuiteRoot = Split-Path -Parent $PSScriptRoot
$refsDir = Join-Path $SuiteRoot 'references'
$refCount = @(Get-ChildItem -LiteralPath $refsDir -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Extension -in @('.png', '.jpg', '.jpeg', '.webp', '.mp4') }).Count

$msg = "Agency Video Suite activa (paridad Claude Code / Antigravity). Lee AGENTS.md, ../_shared/WORKFLOW.md (y solo el modulo de tu bloque en ../_shared/workflow/), docs/WORKFLOW.md, docs/PIEZAS.md y ../_shared/IMPECCABLE-VIDEO-FLOOR.md. Motores de primera clase: HyperFrames (motion-kit v4 + hyperframes catalog), EffectCraft (MCP 9877 / .ectemplate), FilmCraft (MCP 9878 / montaje.py) y FigCraft (MCP 9879). Un bloque por subsesion limpia; verifica con hf-check/qa-export antes de entregar; cero Higgsfield."
if ($refCount -lt 2) {
    $msg += " Pendiente: references/ tiene $refCount archivo(s) visual(es); pide 2-3 referencias reales antes de fijar tokens."
} else {
    $msg += " Referencias visuales detectadas en references/: $refCount archivo(s)."
}

$payload = @{ injectSteps = @(@{ systemMessage = @{ systemMessage = $msg } }) }
Write-Output ($payload | ConvertTo-Json -Compress -Depth 6)
