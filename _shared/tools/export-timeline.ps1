<#
.SYNOPSIS
Exporta el proyecto de FilmCraft de un episodio listo para YouTube: H.264 de alta calidad, master de audio y QA.
Solo cuando el usuario lo pide. Exporta lo ultimo guardado en edit\<ep>.fcproj, con los cambios hechos a mano.
.EXAMPLE
tools\export-timeline.ps1 -EpisodeDir episodes\ep01-slug
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$EpisodeDir,
    [int]$Crf = 14,
    [switch]$SkipSaveCheck
)

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'paths.ps1')
$cli = Resolve-ArtCraftExe -App FilmCraft -Cli -Required
$ep = (Resolve-Path -LiteralPath $EpisodeDir).Path
$suiteCfg = Get-SuiteConfig -StartPath $ep
$name = Split-Path -Leaf $ep
$project = Join-Path $ep "edit\$name.fcproj"
if (-not (Test-Path -LiteralPath $project)) { throw "No existe $project" }
$saved = (Get-Item -LiteralPath $project).LastWriteTime
$auto = Get-ChildItem -LiteralPath (Join-Path $ep 'edit\Auto-Save') -File -ErrorAction SilentlyContinue | Sort-Object LastWriteTime | Select-Object -Last 1
if (-not $SkipSaveCheck -and $auto -and $auto.LastWriteTime -gt $saved.AddSeconds(5)) {
    throw "Hay un autoguardado ($($auto.LastWriteTime.ToString('HH:mm'))) posterior al proyecto guardado ($($saved.ToString('HH:mm'))): pedir al usuario que guarde en FilmCraft, o -SkipSaveCheck si ya confirmo que esta guardado."
}

$final = Join-Path $ep "exports\${name}_youtube.mp4"
for ($k = 2; Test-Path -LiteralPath $final; $k++) { $final = Join-Path $ep "exports\${name}_youtube-v$k.mp4" }
$raw = Join-Path $ep "edit\${name}_export-$PID.mp4"
$cfg = Get-Content -LiteralPath (Join-Path $ep 'edit\montaje.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$tag = & ffprobe -v error -show_entries format_tags=comment -of csv=p=0 (Join-Path $ep "edit\$($cfg.video)")
if ($tag -eq 'borrador') { throw "El timeline aun usa el borrador: falta poner el render final en $($cfg.video)" }
$defaultFps = if ($suiteCfg -and $suiteCfg.fps) { [double]$suiteCfg.fps } else { 30 }
$defaultSize = if ($suiteCfg -and $suiteCfg.width -and $suiteCfg.height) { @([int]$suiteCfg.width, [int]$suiteCfg.height) } else { @(1080, 1920) }
$maxPeak = if ($suiteCfg -and $null -ne $suiteCfg.maxTruePeak) { [double]$suiteCfg.maxTruePeak } else { -1.5 }
$fps = if ($cfg.fps) { $cfg.fps } else { $defaultFps }
$size = if ($cfg.tamano) { $cfg.tamano } else { $defaultSize }

try {
    $params = @{ path = $raw; format = 'h264'; bitrateMode = 'crf'; crf = $Crf; h264Profile = 'high'; hardwareEncoding = 'off'; range = 'entire'; wait = $true } | ConvertTo-Json -Compress
    $out = & $cli --project $project exec file.exportMedia ($params -replace '"', '\"')
    if ($LASTEXITCODE -ne 0 -or -not (Test-Path -LiteralPath $raw)) { throw "FilmCraft no exporto: $($out | Select-Object -Last 8)" }
    & (Join-Path $PSScriptRoot 'master-audio.ps1') -InputPath $raw -OutputPath $final -Bitrate 384k
    if ($LASTEXITCODE -eq 1) { throw 'master-audio fallo.' }
} finally {
    if (Test-Path -LiteralPath $raw) { Remove-Item -LiteralPath $raw }
}
& (Join-Path $PSScriptRoot 'qa-export.ps1') -VideoPath $final -ExpectWidth $size[0] -ExpectHeight $size[1] -ExpectFps $fps -MaxTruePeak $maxPeak -Strict
$code = $LASTEXITCODE
Write-Output "Listo -> $final"
exit $code
