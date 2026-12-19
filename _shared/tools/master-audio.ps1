[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$InputPath,

    [Parameter(Mandatory = $true)]
    [string]$OutputPath,

    [double]$TargetLufs = -14.0,

    [double]$MaxTruePeak = -1.5,

    [double]$Tolerance = 0.3,

    [string]$Bitrate = '256k',

    [int]$MaxPasses = 6
)

$ErrorActionPreference = 'Stop'
$inv = [System.Globalization.CultureInfo]::InvariantCulture

if (-not (Test-Path -LiteralPath $InputPath -PathType Leaf)) {
    throw "No se encontro el archivo: $InputPath"
}
$src = (Resolve-Path -LiteralPath $InputPath).Path
$outDir = Split-Path -Parent ([System.IO.Path]::GetFullPath($OutputPath))
if (-not (Test-Path -LiteralPath $outDir)) {
    New-Item -ItemType Directory -Path $outDir -Force | Out-Null
}
$dst = [System.IO.Path]::GetFullPath($OutputPath)
if ($dst -eq $src) {
    throw 'OutputPath debe ser distinto de InputPath.'
}

function Measure-Loudness([string]$Path) {
    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    $out = (& ffmpeg -hide_banner -nostats -i $Path -vn -af 'ebur128=peak=true' -f null - 2>&1) -join "`n"
    $ErrorActionPreference = $prev
    $summary = if ($out -match '(?s)Summary:(.*)$') { $Matches[1] } else { $out }
    $i = [regex]::Match($summary, 'I:\s*(-?\d+(?:\.\d+)?)\s*LUFS')
    $p = [regex]::Match($summary, 'Peak:\s*(-?(?:\d+(?:\.\d+)?|inf))\s*dBFS')
    if (-not $i.Success -or -not $p.Success) {
        throw "No se pudo medir loudness en $Path"
    }
    $peak = if ($p.Groups[1].Value -match 'inf') { -99.0 } else { [double]::Parse($p.Groups[1].Value, $inv) }
    [pscustomobject]@{ I = [double]::Parse($i.Groups[1].Value, $inv); TP = $peak }
}

$probe = (& ffprobe -v error -show_entries stream=codec_type -of csv=p=0 $src) -join ','
if ($probe -notmatch 'audio') {
    throw "El archivo no tiene pista de audio: $src"
}
$hasVideo = $probe -match 'video'

$raw = Measure-Loudness $src
Write-Output ("Entrada: {0} LUFS | pico {1} dBTP" -f $raw.I, $raw.TP)

$gain = $TargetLufs - $raw.I
$ceilingDb = $MaxTruePeak - 0.6
$best = $null

for ($pass = 1; $pass -le $MaxPasses; $pass++) {
    $limit = [math]::Min(1.0, [math]::Max(0.0626, [math]::Pow(10, $ceilingDb / 20)))
    $af = 'volume={0}dB,aresample=192000,alimiter=limit={1}:attack=1:release=80:level=false,aresample=48000' -f `
        $gain.ToString('0.00', $inv), $limit.ToString('0.0000', $inv)
    $tmp = "$dst.pass$pass.tmp" + [System.IO.Path]::GetExtension($dst)
    $vArgs = if ($hasVideo) { @('-c:v', 'copy') } else { @('-vn') }
    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    & ffmpeg -hide_banner -loglevel error -y -i $src @vArgs -af $af -c:a aac -b:a $Bitrate -ar 48000 -movflags +faststart $tmp
    $code = $LASTEXITCODE
    $ErrorActionPreference = $prev
    if ($code -ne 0) { throw "ffmpeg fallo en la pasada $pass" }

    $m = Measure-Loudness $tmp
    Write-Output ("Pasada {0}: ganancia {1} dB, techo {2} dBFS -> {3} LUFS | {4} dBTP" -f `
        $pass, $gain.ToString('0.00', $inv), $ceilingDb.ToString('0.0', $inv), $m.I, $m.TP)

    $okPeak = $m.TP -le $MaxTruePeak
    $okLoud = [math]::Abs($m.I - $TargetLufs) -le $Tolerance
    if ($okPeak -and (-not $best -or [math]::Abs($m.I - $TargetLufs) -lt [math]::Abs($best.I - $TargetLufs))) {
        if ($best) { Remove-Item -LiteralPath $best.File -Force }
        $best = [pscustomobject]@{ File = $tmp; I = $m.I; TP = $m.TP }
    } else {
        Remove-Item -LiteralPath $tmp -Force
    }
    if ($okPeak -and $okLoud) { break }

    if (-not $okPeak) { $ceilingDb -= ($m.TP - $MaxTruePeak) + 0.2 }
    $gain += 1.3 * ($TargetLufs - $m.I)
}

if (-not $best) {
    throw "No se alcanzo True Peak <= $MaxTruePeak dBTP en $MaxPasses pasadas. Revisa la mezcla (transitorios muy altos)."
}
Move-Item -LiteralPath $best.File -Destination $dst -Force
$within = [math]::Abs($best.I - $TargetLufs) -le $Tolerance
Write-Output ("Master -> {0}" -f $dst)
Write-Output ("Resultado: {0} LUFS (objetivo {1} +/- {2}) | {3} dBTP (max {4}){5}" -f `
    $best.I, $TargetLufs, $Tolerance, $best.TP, $MaxTruePeak, $(if ($within) { '' } else { ' | AVISO: loudness fuera de tolerancia; el limitador esta aplastando, baja densidad de SFX o sube la mezcla base.' }))
if (-not $within) { exit 2 }
exit 0
