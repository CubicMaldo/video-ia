[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$VideoPath,

    [Parameter(Mandatory = $true)]
    [string]$ClipsJson,

    [string]$OutDir = '',

    [switch]$Vertical
)

$ErrorActionPreference = 'Stop'
$inv = [System.Globalization.CultureInfo]::InvariantCulture

if (-not (Test-Path -LiteralPath $VideoPath -PathType Leaf)) {
    throw "No se encontro el video: $VideoPath"
}
if (-not (Test-Path -LiteralPath $ClipsJson -PathType Leaf)) {
    throw "No se encontro clips.json: $ClipsJson"
}

$video = (Resolve-Path -LiteralPath $VideoPath).Path
$jsonFile = (Resolve-Path -LiteralPath $ClipsJson).Path

if ([string]::IsNullOrWhiteSpace($OutDir)) {
    $OutDir = Join-Path (Split-Path -Parent $jsonFile) 'exports\clips'
}
if (-not (Test-Path -LiteralPath $OutDir)) {
    New-Item -ItemType Directory -Path $OutDir -Force | Out-Null
}

$parsed = Get-Content -Raw -LiteralPath $jsonFile -Encoding UTF8 | ConvertFrom-Json
$clips = if ($parsed -is [System.Array]) { $parsed } else { @($parsed) }
if ($clips.Count -eq 0) {
    throw "clips.json no contiene clips."
}

$exported = 0
foreach ($clip in $clips) {
    $id = if ($clip.id) { ($clip.id -replace '[^a-zA-Z0-9_-]', '-') } else { "clip-{0:d2}" -f ($exported + 1) }
    $start = [double]$clip.startSec
    $end   = [double]$clip.endSec
    $dur   = $end - $start
    if ($dur -le 0.2) {
        Write-Warning "Saltando $id (duracion invalida: $start -> $end)"
        continue
    }

    $suffix = if ($Vertical) { '_9x16' } else { '' }
    $outPath = Join-Path $OutDir ("{0}{1}.mp4" -f $id, $suffix)
    $startStr = $start.ToString('0.###', $inv)
    $durStr   = $dur.ToString('0.###', $inv)

    $ffArgs = @('-hide_banner', '-loglevel', 'error', '-y', '-ss', $startStr, '-i', $video, '-t', $durStr)
    if ($Vertical) {
        $ffArgs += @('-vf', 'crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920:flags=lanczos')
    }
    $ffArgs += @('-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', $outPath)

    & ffmpeg @ffArgs
    if ($LASTEXITCODE -ne 0) {
        throw "ffmpeg fallo al cortar $id -> $outPath"
    }
    Write-Output ("OK [{0}] {1}s -> {2}" -f $id, $dur.ToString('0.0', $inv), $outPath)
    $exported++
}

Write-Output "Exportados $exported clip(s) en $OutDir"
