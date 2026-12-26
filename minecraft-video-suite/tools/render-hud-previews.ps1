<#
.SYNOPSIS
Renders every HUD template in assets\hud-templates to review it in motion and to hand it to FilmCraft.
FilmCraft cannot open .ectemplate/.ecproj (EffectCraft-only); it imports the ProRes 4444 alpha .mov written here.

.EXAMPLE
.\tools\render-hud-previews.ps1
.\tools\render-hud-previews.ps1 -Slug c1-mob-vs-mob-clash -Values mi-override.json -Overlay
#>
param(
    [string[]]$Slug,
    [string]$Values,
    [switch]$Overlay,
    [switch]$NoReel
)
$ErrorActionPreference = 'Stop'
function Invoke-Quiet([string]$Exe, [string[]]$ArgList) {
    $ErrorActionPreference = 'Continue'
    & $Exe @ArgList 2>&1 | Out-Null
    return $LASTEXITCODE
}
try {
    $SuiteRoot = Split-Path -Parent $PSScriptRoot
    . (Join-Path (Split-Path -Parent $SuiteRoot) '_shared\tools\paths.ps1')
    $root = Join-Path $SuiteRoot 'assets\hud-templates'
    $cli = Resolve-ArtCraftExe -App EffectCraft -Cli -Required
    $scene = Join-Path $root '_sprites\_scene_check.png'
    $work = Join-Path $env:TEMP 'hud-previews'
    foreach ($exe in @($cli, $scene)) { if (-not (Test-Path $exe)) { throw "No existe: $exe" } }
    if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { throw 'ffmpeg no está en PATH' }
    New-Item -ItemType Directory -Force $work | Out-Null

    $templates = Get-ChildItem $root -Recurse -Filter *.ectemplate | Where-Object { $_.Directory.Name -eq $_.BaseName -and (-not $Slug -or $Slug -contains $_.BaseName) } | Sort-Object BaseName
    if (-not $templates) { throw 'No se encontraron plantillas .ectemplate' }

    $previews = @()
    foreach ($t in $templates) {
        $name = $t.BaseName
        $tmpTpl = Join-Path $work $t.Name
        $mov = Join-Path $work "$name.mov"
        Copy-Item $t.FullName $tmpTpl -Force
        $renderArgs = @('render', '--template', $tmpTpl, '--format', 'prores', '--channels', 'rgba', '--out', $mov)
        if ($Values) { $renderArgs += @('--values', (Resolve-Path $Values).Path) }
        $code = Invoke-Quiet $cli $renderArgs
        if ($code -ne 0 -or -not (Test-Path $mov)) { throw "Falló el render de $name" }

        $mp4 = Join-Path $t.DirectoryName 'preview.mp4'
        $code = Invoke-Quiet 'ffmpeg' @('-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-i', $scene, '-i', $mov,
            '-filter_complex', '[0:v][1:v]overlay=shortest=1,format=yuv420p', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-r', '30', $mp4)
        if ($code -ne 0) { throw "Falló la composición de $name" }
        if ($Overlay) { Copy-Item $mov (Join-Path $t.DirectoryName "${name}_overlay.mov") -Force }
        $previews += $mp4
        Write-Output "OK  $name -> $mp4"
    }

    if (-not $NoReel -and $previews.Count -gt 1) {
        $list = Join-Path $work 'reel.txt'
        $previews | ForEach-Object { "file '$($_ -replace '\\', '/')'" } | Set-Content -Encoding ascii $list
        $reel = Join-Path $root '_previews_reel.mp4'
        $code = Invoke-Quiet 'ffmpeg' @('-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', $list, '-c', 'copy', $reel)
        if ($code -ne 0) { throw 'Falló el reel' }
        Write-Output "REEL $reel"
    }
    exit 0
} catch {
    Write-Error $_
    exit 1
}
