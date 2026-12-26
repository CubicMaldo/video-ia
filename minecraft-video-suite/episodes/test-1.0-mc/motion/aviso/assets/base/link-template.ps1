param(
  [Parameter(Mandatory = $true)]
  [string]$TemplateDir,
  [switch]$Snapshot,
  [switch]$Check,
  [double]$At = 1.6
)

$ErrorActionPreference = "Stop"
$repoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\..\..")
$baseDir = Resolve-Path $PSScriptRoot
$fontsDir = Resolve-Path (Join-Path $baseDir "fonts")
$spritesDir = Resolve-Path (Join-Path $baseDir "..\_sprites")
$sfxDir = Resolve-Path (Join-Path $repoRoot "assets\sfx\ui")
$tplPath = Resolve-Path $TemplateDir
$assetsDir = Join-Path $tplPath "assets"

New-Item -ItemType Directory -Force -Path $assetsDir | Out-Null

$links = @(
  @{ Name = "base"; Target = $baseDir.Path },
  @{ Name = "fonts"; Target = $fontsDir.Path },
  @{ Name = "sprites"; Target = $spritesDir.Path },
  @{ Name = "sfx"; Target = $sfxDir.Path }
)

foreach ($l in $links) {
  $linkPath = Join-Path $assetsDir $l.Name
  if (-not (Test-Path $linkPath)) {
    New-Item -ItemType Junction -Path $linkPath -Target $l.Target | Out-Null
    Write-Output "Linked $linkPath -> $($l.Target)"
  }
}

$cli = Join-Path $repoRoot ".agents\skills\hyperframes\scripts\plugin-cli.mjs"

function New-ShortStagingDir([string]$srcTpl) {
  $stage = Join-Path $env:TEMP ("hf_short_" + [guid]::NewGuid().ToString("N").Substring(0, 8))
  New-Item -ItemType Directory -Force -Path $stage | Out-Null
  New-Item -ItemType Directory -Force -Path (Join-Path $stage "assets") | Out-Null

  # Copia archivos del proyecto (CSS/JS/JSON, excluyendo index.html que adaptamos a 9:16)
  Get-ChildItem $srcTpl -File | Where-Object { $_.Extension -in ".css", ".js", ".json" } | ForEach-Object {
    Copy-Item $_.FullName (Join-Path $stage $_.Name) -Force
  }
  if (Test-Path (Join-Path $srcTpl "compositions")) {
    Copy-Item (Join-Path $srcTpl "compositions") (Join-Path $stage "compositions") -Recurse -Force
  }

  # Adapta index.html a modo 9:16 (1080x1920, short_form: true)
  $html = Get-Content (Join-Path $srcTpl "index.html") -Raw -Encoding UTF8
  $html = $html -replace 'data-width="1920"', 'data-width="1080"'
  $html = $html -replace 'data-height="1080"', 'data-height="1920"'
  $html = $html -replace 'data-aspect="16:9"', 'data-aspect="9:16"'
  $html = $html -replace '("id"\s*:\s*"short_form"[^}]*"default"\s*:\s*)false', '${1}true'
  [System.IO.File]::WriteAllText((Join-Path $stage "index.html"), $html, [System.Text.UTF8Encoding]::new($false))

  # Junctions de assets
  New-Item -ItemType Junction -Path (Join-Path $stage "assets\base") -Target $baseDir.Path | Out-Null
  New-Item -ItemType Junction -Path (Join-Path $stage "assets\fonts") -Target $fontsDir.Path | Out-Null
  New-Item -ItemType Junction -Path (Join-Path $stage "assets\sprites") -Target $spritesDir.Path | Out-Null
  New-Item -ItemType Junction -Path (Join-Path $stage "assets\sfx") -Target $sfxDir.Path | Out-Null
  return $stage
}

if ($Check) {
  Write-Output "=== CHECK 16:9 ($($tplPath.Path)) ==="
  $out16 = node $cli check --json --no-cache $tplPath.Path
  $json16 = ($out16 | Where-Object { $_ -match '^\{' -or $_ -match '^\s' -or $_ -match '^\}' }) -join "`n"
  $parsed16 = $json16 | ConvertFrom-Json
  Write-Output ("16:9 ok=$($parsed16.ok) lintErr=$($parsed16.lint.errorCount) runtimeErr=$($parsed16.runtime.errorCount) layoutErr=$($parsed16.layout.errorCount) contrastErr=$($parsed16.contrast.errorCount) craftErr=$($parsed16.craft.errorCount)")
  if (-not $parsed16.ok) {
    Write-Output $json16
  }

  $shortDir = New-ShortStagingDir $tplPath.Path
  try {
    Write-Output "=== CHECK 9:16 ($($tplPath.Path)) ==="
    $out9 = node $cli check --json --no-cache $shortDir
    $json9 = ($out9 | Where-Object { $_ -match '^\{' -or $_ -match '^\s' -or $_ -match '^\}' }) -join "`n"
    $parsed9 = $json9 | ConvertFrom-Json
    Write-Output ("9:16 ok=$($parsed9.ok) lintErr=$($parsed9.lint.errorCount) runtimeErr=$($parsed9.runtime.errorCount) layoutErr=$($parsed9.layout.errorCount) contrastErr=$($parsed9.contrast.errorCount) craftErr=$($parsed9.craft.errorCount)")
    if (-not $parsed9.ok) {
      Write-Output $json9
    }
  } finally {
    if (Test-Path $shortDir) { cmd /c "rmdir /s /q `"$shortDir`"" | Out-Null }
  }
}

if ($Snapshot) {
  $sceneBg = Join-Path $spritesDir "_scene_check_test02.png"
  $tmpOut = Join-Path $env:TEMP ("hf_snap_" + [guid]::NewGuid().ToString("N").Substring(0, 8))
  New-Item -ItemType Directory -Force -Path $tmpOut | Out-Null

  # Captura 16:9 pasando el directorio completo del proyecto (sirve assets/)
  $outDir16 = Join-Path $tmpOut "16x9"
  node $cli snapshot $tplPath.Path --at $At --no-end --out $outDir16 | Out-Null
  $png16 = Get-ChildItem $outDir16 -Filter "*.png" | Select-Object -First 1

  # Captura 9:16 desde staging temporal
  $shortDir = New-ShortStagingDir $tplPath.Path
  $outDir9 = Join-Path $tmpOut "9x16"
  try {
    node $cli snapshot $shortDir --at $At --no-end --out $outDir9 | Out-Null
    $png9 = Get-ChildItem $outDir9 -Filter "*.png" | Select-Object -First 1
  } finally {
    if (Test-Path $shortDir) { cmd /c "rmdir /s /q `"$shortDir`"" | Out-Null }
  }

  $pyCode = @"
from PIL import Image, ImageEnhance
import sys

def composite(bg_path, fg_path, out_path, w, h):
    bg = Image.open(bg_path).convert('RGBA')
    bw, bh = bg.size
    scale = max(w / bw, h / bh)
    nw, nh = int(round(bw * scale)), int(round(bh * scale))
    bg = bg.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - w) // 2
    top = (nh - h) // 2
    bg = bg.crop((left, top, left + w, top + h))
    bg = ImageEnhance.Brightness(bg).enhance(0.72)
    fg = Image.open(fg_path).convert('RGBA')
    if fg.size != (w, h):
        fg = fg.resize((w, h), Image.Resampling.LANCZOS)
    out = Image.alpha_composite(bg, fg).convert('RGB')
    out.save(out_path)

mode = sys.argv[1]
if mode == '16':
    composite(sys.argv[2], sys.argv[3], sys.argv[4], 1920, 1080)
elif mode == '9':
    composite(sys.argv[2], sys.argv[3], sys.argv[4], 1080, 1920)
"@

  if ($png16) {
    $out16 = Join-Path $tplPath "preview_16x9.png"
    python -c $pyCode "16" $sceneBg $png16.FullName $out16
    Write-Output "Saved $out16"
  }
  if ($png9) {
    $out9 = Join-Path $tplPath "preview_9x16.png"
    python -c $pyCode "9" $sceneBg $png9.FullName $out9
    Write-Output "Saved $out9"
  }
  if (Test-Path $tmpOut) { Remove-Item -Recurse -Force $tmpOut }
}
