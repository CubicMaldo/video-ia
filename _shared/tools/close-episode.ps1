<#
.SYNOPSIS
Asistente de cierre de episodio (Etapa 12): verifica brief.md, QA, retention-tracker.csv (craft_check y next_experiment),
reporte de tokens (Claude Code + Antigravity) y estado de Git.
.EXAMPLE
powershell -ExecutionPolicy Bypass -File tools\close-episode.ps1 -EpisodeDir episodes\ep04-sift
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$EpisodeDir
)

$ErrorActionPreference = 'Stop'
$ep = (Resolve-Path -LiteralPath $EpisodeDir).Path
$name = Split-Path -Leaf $ep
$episodesDir = Split-Path -Parent $ep
$suiteRoot = Split-Path -Parent $episodesDir
$sharedTools = $PSScriptRoot

$pending = New-Object System.Collections.Generic.List[string]

Write-Output "=== Cierre Etapa 12: $name ($(Split-Path -Leaf $suiteRoot)) ==="

# 1. brief.md
$brief = Join-Path $ep 'brief.md'
if (Test-Path -LiteralPath $brief) {
    $briefTxt = Get-Content -LiteralPath $brief -Raw -Encoding UTF8
    $dates = ([regex]::Matches($briefTxt, '20\d\d-\d\d-\d\d')).Count
    Write-Output "  [OK]   brief.md presente ($dates fecha(s) registradas)"
    if ($dates -eq 0) { $pending.Add('Registrar fechas de aprobacion y cambios en brief.md.') }
} else {
    Write-Output '  [WARN] Falta brief.md'
    $pending.Add('Crear o completar brief.md.')
}

# 2. QA report
$qaRep = Join-Path $ep 'qa\report.json'
if (Test-Path -LiteralPath $qaRep) {
    $qa = Get-Content -LiteralPath $qaRep -Raw -Encoding UTF8 | ConvertFrom-Json
    Write-Output "  [OK]   qa/report.json -> verdict=$($qa.verdict) | $($qa.width)x$($qa.height) @ $($qa.fps) fps | $($qa.durationSec)s | LUFS=$($qa.integratedLUFS) | Peak=$($qa.truePeakDbFS) dBTP"
    if ($qa.verdict -eq 'FAIL') { $pending.Add('qa/report.json esta en FAIL: corregir antes de cerrar.') }
} else {
    Write-Output '  [INFO] Sin qa/report.json (pendiente de export final o en borrador).'
}

# 3. retention-tracker.csv
$tracker = Join-Path $episodesDir 'retention-tracker.csv'
if (Test-Path -LiteralPath $tracker) {
    $rows = @(Import-Csv -LiteralPath $tracker)
    $row = $rows | Where-Object { $_.episode -eq $name } | Select-Object -Last 1
    if ($row) {
        Write-Output "  [OK]   En retention-tracker.csv: views=$($row.views) | viewed_vs_swiped=$($row.viewed_vs_swiped_pct)% | avd=$($row.avd_pct)%"
        if ([string]::IsNullOrWhiteSpace($row.craft_check)) {
            Write-Output '  [WARN] craft_check esta vacio en retention-tracker.csv'
            $pending.Add('Completar craft_check en episodes/retention-tracker.csv (progreso de idea, packaging, intro y ritmo).')
        }
        if ([string]::IsNullOrWhiteSpace($row.next_experiment)) {
            Write-Output '  [WARN] next_experiment esta vacio en retention-tracker.csv'
            $pending.Add('Definir 1 unico next_experiment en episodes/retention-tracker.csv para el siguiente episodio.')
        }
    } else {
        Write-Output "  [WARN] '$name' aun no esta en episodes/retention-tracker.csv"
        $pending.Add("Registrar metricas 16-24 h, craft_check y next_experiment de '$name' en episodes/retention-tracker.csv.")
    }
} else {
    Write-Output '  [WARN] No existe episodes/retention-tracker.csv'
}

# 4. Token report (Claude Code + Antigravity)
Write-Output ''
Write-Output '== Reporte de tokens (Claude Code + Antigravity) =='
Push-Location $suiteRoot
try {
    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    & python (Join-Path $sharedTools 'token-report.py') $name 2>&1 | Out-Host
    $ErrorActionPreference = $prev
} finally {
    Pop-Location
}

# 5. Checklist de cierre y estado git
Write-Output ''
Write-Output '== Pendientes de Etapa 12 =='
if ($pending.Count -eq 0) {
    Write-Output '  Todo lo verificable automaticamente esta completo.'
} else {
    foreach ($p in $pending) { Write-Output "  - $p" }
}
Write-Output '  - Piezas nuevas reutilizables -> registrar en docs/PIEZAS.md (si aplica).'
Write-Output '  - Commit limpio de cambios en herramientas/docs (sin renders ni .wav).'
exit 0
