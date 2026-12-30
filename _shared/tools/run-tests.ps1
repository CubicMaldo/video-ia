<#
.SYNOPSIS
Ejecuta toda la suite de verificacion del monorepo video-ia:
  1. Paridad de suites y junctions (sync-suites.ps1 -Check)
  2. Sintaxis PowerShell y Node (.mjs)
  3. Tests Python estandar (montaje, tempo, sfx_mix, token-report, mc_shots)
  4. Tests Blender-Python (check_scene, render_quieto, sombras) usando Blender 4.5
  5. Smoke test real de qa-export.ps1 + tempo.py + limite -1.5 dBTP
.EXAMPLE
powershell -ExecutionPolicy Bypass -File _shared\tools\run-tests.ps1
#>
[CmdletBinding()]
param(
    [switch]$SkipBlender
)

$ErrorActionPreference = 'Stop'
$Tools = $PSScriptRoot
$Shared = Split-Path -Parent $Tools
$Repo = Split-Path -Parent $Shared
. (Join-Path $Tools 'paths.ps1')

$passed = 0
$failed = 0

function Run-Check {
    param([string]$Label, [scriptblock]$Body)
    Write-Output "== $Label"
    try {
        & $Body
        $script:passed++
        Write-Output "   OK"
    } catch {
        $script:failed++
        Write-Output "   FAIL: $_"
    }
}

# 1. Paridad de suites
Run-Check 'sync-suites.ps1 -Check' {
    & (Join-Path $Tools 'sync-suites.ps1') -Check | Out-Host
    if ($LASTEXITCODE -ne 0) { throw "sync-suites fallo (exit $LASTEXITCODE)" }
}

# 2. Sintaxis PowerShell y Node (.mjs)
Run-Check 'Sintaxis PowerShell (_shared/tools y suites)' {
    $psFiles = @(Get-ChildItem -Path $Tools, (Join-Path $Repo 'agency-video-suite\tools'), (Join-Path $Repo 'minecraft-video-suite\tools') -Filter '*.ps1' -File -ErrorAction SilentlyContinue)
    $errs = @()
    foreach ($f in $psFiles) {
        $tokens = $null; $parseErrs = $null
        [void][System.Management.Automation.Language.Parser]::ParseFile($f.FullName, [ref]$tokens, [ref]$parseErrs)
        if ($parseErrs.Count -gt 0) { $errs += "$($f.Name): $($parseErrs[0].Message)" }
    }
    if ($errs.Count -gt 0) { throw ($errs -join '; ') }
    Write-Output "   $($psFiles.Count) scripts .ps1 validos"
}

Run-Check 'Sintaxis Node (_shared/tools/*.mjs)' {
    $mjsFiles = @(Get-ChildItem -Path $Tools -Filter '*.mjs' -File)
    foreach ($f in $mjsFiles) {
        & node --check $f.FullName
        if ($LASTEXITCODE -ne 0) { throw "Sintaxis invalida en $($f.Name)" }
    }
    Write-Output "   $($mjsFiles.Count) scripts .mjs validos"
}

# 3. Tests Python estandar
foreach ($t in @('test_montaje.py', 'test_tempo.py', 'test_sfx_mix.py', 'test_token_report.py', 'test_colab_render.py', 'test_freno_gasto.py')) {
    $p = Join-Path $Tools $t
    Run-Check "Python $t" {
        $prevEap = $ErrorActionPreference
        $ErrorActionPreference = 'Continue'
        $out = & python $p 2>&1
        $code = $LASTEXITCODE
        $ErrorActionPreference = $prevEap
        if ($code -ne 0) {
            $out | ForEach-Object { "$_" } | Out-Host
            throw "$t fallo (exit $code)"
        }
    }
}

$mcTest = Join-Path $Repo 'minecraft-video-suite\tools\test_mc_shots.py'
if (Test-Path -LiteralPath $mcTest) {
    Run-Check 'Python minecraft/test_mc_shots.py' {
        $prevEap = $ErrorActionPreference
        $ErrorActionPreference = 'Continue'
        $out = & python $mcTest 2>&1
        $code = $LASTEXITCODE
        $ErrorActionPreference = $prevEap
        if ($code -ne 0) {
            $out | ForEach-Object { "$_" } | Out-Host
            throw "test_mc_shots fallo (exit $code)"
        }
    }
}

Run-Check 'Python trend-scout.py --selftest' {
    $prevEap = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $out = & python (Join-Path $Tools 'trend-scout.py') --selftest 2>&1
    $code = $LASTEXITCODE
    $ErrorActionPreference = $prevEap
    if ($code -ne 0) {
        $out | ForEach-Object { "$_" } | Out-Host
        throw "trend-scout selftest fallo (exit $code)"
    }
}

# 4. Tests Blender-Python (bpy)
if (-not $SkipBlender) {
    $blender = Resolve-BlenderExe
    if ($blender) {
        foreach ($bt in @('test_check_scene.py', 'test_render_quieto.py', 'test_sombras.py')) {
            $bp = Join-Path $Tools $bt
            Run-Check "Blender 4.5 $bt" {
                $prevEap = $ErrorActionPreference
                $ErrorActionPreference = 'Continue'
                $out = & $blender -b --factory-startup --python-exit-code 1 -P $bp 2>&1
                $code = $LASTEXITCODE
                $ErrorActionPreference = $prevEap
                if ($code -ne 0) {
                    $out | Select-Object -Last 20 | ForEach-Object { "$_" } | Out-Host
                    throw "$bt fallo (exit $code)"
                }
            }
        }
    } else {
        Write-Warning 'Blender no encontrado; tests bpy omitidos.'
    }
}

# 5. Smoke test de qa-export.ps1 + tempo.py + limite -1.5 dBTP
Run-Check 'Smoke test qa-export.ps1 + tempo.py + limite -1.5 dBTP' {
    $tmp = Join-Path $env:TEMP "video-ia-qa-smoke-$PID"
    New-Item -ItemType Directory -Force -Path $tmp | Out-Null
    try {
        $mp4 = Join-Path $tmp 'sample.mp4'
        & ffmpeg -v error -y -f lavfi -i 'testsrc2=s=320x180:d=2.5:r=30' -f lavfi -i 'sine=f=440:d=2.5,volume=-14dB' -pix_fmt yuv420p -c:v libx264 -c:a aac -shortest $mp4
        if ($LASTEXITCODE -ne 0) { throw 'ffmpeg no pudo crear sample.mp4' }

        $qaDir = Join-Path $tmp 'qa'
        & (Join-Path $Tools 'qa-export.ps1') -VideoPath $mp4 -OutDir $qaDir -ExpectWidth 320 -ExpectHeight 180 -ExpectFps 30 -RunTempo -Strict | Out-Null
        if ($LASTEXITCODE -ne 0) { throw "qa-export fallo inesperadamente (exit $LASTEXITCODE)" }
        $rep = Get-Content -LiteralPath (Join-Path $qaDir 'report.json') -Raw -Encoding UTF8 | ConvertFrom-Json
        if (-not $rep.tempo -or $rep.tempo.medianAreaPct -lt 6.0) { throw 'tempo.py no reporto actividad esperada en report.json' }
        if ($rep.failures.Count -ne 0) { throw "Se esperaba 0 fallos, hubo $($rep.failures.Count)" }

        # Verificar que un audio por encima de -1.5 dBTP dispara FAIL en -Strict
        $hotMp4 = Join-Path $tmp 'hot.mp4'
        & ffmpeg -v error -y -f lavfi -i 'testsrc2=s=320x180:d=1.5:r=30' -f lavfi -i 'aevalsrc=0.95*sin(2*PI*440*t):d=1.5' -pix_fmt yuv420p -c:v libx264 -c:a aac -shortest $hotMp4
        if ($LASTEXITCODE -ne 0) { throw 'ffmpeg no pudo crear hot.mp4' }
        $qaHot = Join-Path $tmp 'qa-hot'
        & (Join-Path $Tools 'qa-export.ps1') -VideoPath $hotMp4 -OutDir $qaHot -NoTempo -Strict | Out-Null
        if ($LASTEXITCODE -eq 0) { throw 'qa-export debio fallar con pico > -1.5 dBTP' }
        $hotRep = Get-Content -LiteralPath (Join-Path $qaHot 'report.json') -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($hotRep.verdict -ne 'FAIL') { throw "Se esperaba verdict=FAIL, salio $($hotRep.verdict)" }
    } finally {
        Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue
    }
}

Write-Output ''
Write-Output "RESUMEN run-tests: $passed OK | $failed FAIL"
if ($failed -gt 0) { exit 1 }
exit 0
