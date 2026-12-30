[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$VideoPath,

    [string]$OutDir = '',

    [int]$MaxTiles = 16,

    [double]$SilenceDb = -40,

    [double]$SilenceMinSec = 1.5,

    [double]$TargetLufs = -14.0,

    [double]$LufsTolerance = 1.0,

    [double]$MaxTruePeak = -1.5,

    [int]$ExpectWidth = 0,

    [int]$ExpectHeight = 0,

    [double]$ExpectFps = 0,

    [double]$MinSec = 0,

    [double]$MaxSec = 0,

    [double]$FreezeMinSec = 0.8,

    [switch]$RunTempo,

    [switch]$NoTempo,

    [double]$TempoTail = 1.2,

    [double]$TempoMinMedianPct = 6.0,

    [double]$TempoMaxQuietPct = 25.0,

    [double]$MinAvgLuma = 0.0,

    [int]$MaxDarkRunSec = 0,

    [double]$DarkLumaThreshold = 70.0,

    [switch]$Strict
)

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'paths.ps1')

if (-not (Test-Path -LiteralPath $VideoPath -PathType Leaf)) {
    throw "No se encontro el video: $VideoPath"
}

$video = (Resolve-Path -LiteralPath $VideoPath).Path
$videoItem = Get-Item -LiteralPath $video
$suiteCfg = Get-SuiteConfig -StartPath $video
if ($suiteCfg) {
    if (-not $PSBoundParameters.ContainsKey('TargetLufs') -and $null -ne $suiteCfg.targetLufs) { $TargetLufs = [double]$suiteCfg.targetLufs }
    if (-not $PSBoundParameters.ContainsKey('MaxTruePeak') -and $null -ne $suiteCfg.maxTruePeak) { $MaxTruePeak = [double]$suiteCfg.maxTruePeak }
    if (-not $PSBoundParameters.ContainsKey('FreezeMinSec') -and $null -ne $suiteCfg.freezeMinSec) { $FreezeMinSec = [double]$suiteCfg.freezeMinSec }
    if (-not $PSBoundParameters.ContainsKey('RunTempo') -and -not $NoTempo -and $suiteCfg.runTempo) { $RunTempo = $true }
    if (-not $PSBoundParameters.ContainsKey('TempoTail') -and $null -ne $suiteCfg.tempoTail) { $TempoTail = [double]$suiteCfg.tempoTail }
    if (-not $PSBoundParameters.ContainsKey('TempoMinMedianPct') -and $null -ne $suiteCfg.tempoMinMedianPct) { $TempoMinMedianPct = [double]$suiteCfg.tempoMinMedianPct }
    if (-not $PSBoundParameters.ContainsKey('TempoMaxQuietPct') -and $null -ne $suiteCfg.tempoMaxQuietPct) { $TempoMaxQuietPct = [double]$suiteCfg.tempoMaxQuietPct }
    if (-not $PSBoundParameters.ContainsKey('MinAvgLuma') -and $null -ne $suiteCfg.minAvgLuma) { $MinAvgLuma = [double]$suiteCfg.minAvgLuma }
    if (-not $PSBoundParameters.ContainsKey('MaxDarkRunSec') -and $null -ne $suiteCfg.maxDarkRunSec) { $MaxDarkRunSec = [int]$suiteCfg.maxDarkRunSec }
    if (-not $PSBoundParameters.ContainsKey('DarkLumaThreshold') -and $null -ne $suiteCfg.darkLumaThreshold) { $DarkLumaThreshold = [double]$suiteCfg.darkLumaThreshold }
}

if ([string]::IsNullOrWhiteSpace($OutDir)) {
    if ($videoItem.Directory.Name -eq 'exports') {
        $OutDir = Join-Path $videoItem.Directory.Parent.FullName 'qa'
    } else {
        $OutDir = Join-Path $videoItem.DirectoryName 'qa'
    }
}

if (-not (Test-Path -LiteralPath $OutDir)) {
    New-Item -ItemType Directory -Path $OutDir -Force | Out-Null
}

$contactSheet = Join-Path $OutDir 'contact-sheet.jpg'
$reportPath = Join-Path $OutDir 'report.json'

$probeRaw = & ffprobe -v error -print_format json -show_format -show_streams $video
if ($LASTEXITCODE -ne 0) {
    throw "ffprobe fallo en $video"
}
$probe = $probeRaw | ConvertFrom-Json
$vStream = $probe.streams | Where-Object { $_.codec_type -eq 'video' } | Select-Object -First 1
$aStream = $probe.streams | Where-Object { $_.codec_type -eq 'audio' } | Select-Object -First 1
if (-not $vStream) {
    throw "El archivo no contiene pista de video: $video"
}

$inv = [System.Globalization.CultureInfo]::InvariantCulture
$duration = [double]::Parse($probe.format.duration, $inv)
$fpsParts = $vStream.r_frame_rate -split '/'
$fps = if ($fpsParts.Count -eq 2 -and [double]$fpsParts[1] -gt 0) {
    [math]::Round(([double]$fpsParts[0] / [double]$fpsParts[1]), 3)
} else {
    0
}

$prevEap = $ErrorActionPreference
$ErrorActionPreference = 'Continue'

$loudI = $null
$truePeak = $null
$loudRange = $null
$silences = New-Object System.Collections.Generic.List[object]
if ($aStream) {
    $aOut = (& ffmpeg -hide_banner -nostats -i $video -vn -af "ebur128=peak=true,silencedetect=n=${SilenceDb}dB:d=${SilenceMinSec}" -f null - 2>&1) -join "`n"
    $summaryBlock = if ($aOut -match '(?s)Summary:(.*)$') { $Matches[1] } else { $aOut }
    $iMatches = [regex]::Matches($summaryBlock, 'I:\s*(-?\d+(?:\.\d+)?)\s*LUFS')
    if ($iMatches.Count -gt 0) {
        $loudI = [double]::Parse($iMatches[$iMatches.Count - 1].Groups[1].Value, $inv)
    }
    $pMatches = [regex]::Matches($summaryBlock, 'Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS')
    if ($pMatches.Count -gt 0) {
        $truePeak = [double]::Parse($pMatches[$pMatches.Count - 1].Groups[1].Value, $inv)
    }
    $lraMatch = [regex]::Match($summaryBlock, 'LRA:\s*(-?\d+(?:\.\d+)?)\s*LU')
    if ($lraMatch.Success) {
        $loudRange = [double]::Parse($lraMatch.Groups[1].Value, $inv)
    }
    $starts = [regex]::Matches($aOut, 'silence_start:\s*(-?\d+(?:\.\d+)?)')
    $ends = [regex]::Matches($aOut, 'silence_end:\s*(-?\d+(?:\.\d+)?)')
    for ($k = 0; $k -lt $starts.Count; $k++) {
        $s = [double]::Parse($starts[$k].Groups[1].Value, $inv)
        $e = if ($k -lt $ends.Count) { [double]::Parse($ends[$k].Groups[1].Value, $inv) } else { $duration }
        $silences.Add([ordered]@{ start = [math]::Round($s, 2); end = [math]::Round($e, 2) })
    }
}

$vOut = (& ffmpeg -hide_banner -nostats -i $video -an -vf "blackdetect=d=0.4:pix_th=0.10,freezedetect=n=0.003:d=$($FreezeMinSec.ToString($inv))" -f null - 2>&1) -join "`n"
$blacks = New-Object System.Collections.Generic.List[object]
foreach ($m in [regex]::Matches($vOut, 'black_start:\s*(\d+(?:\.\d+)?)\s+black_end:\s*(\d+(?:\.\d+)?)')) {
    $blacks.Add([ordered]@{ start = [math]::Round([double]::Parse($m.Groups[1].Value, $inv), 2); end = [math]::Round([double]::Parse($m.Groups[2].Value, $inv), 2) })
}
$freezes = New-Object System.Collections.Generic.List[object]
$fStarts = [regex]::Matches($vOut, 'freeze_start:\s*(\d+(?:\.\d+)?)')
$fEnds = [regex]::Matches($vOut, 'freeze_end:\s*(\d+(?:\.\d+)?)')
for ($k = 0; $k -lt $fStarts.Count; $k++) {
    $s = [double]::Parse($fStarts[$k].Groups[1].Value, $inv)
    $e = if ($k -lt $fEnds.Count) { [double]::Parse($fEnds[$k].Groups[1].Value, $inv) } else { $duration }
    $freezes.Add([ordered]@{ start = [math]::Round($s, 2); end = [math]::Round($e, 2) })
}

$safeDuration = [math]::Max($duration, 0.5)
$interval = [math]::Max(0.25, $safeDuration / $MaxTiles)
$cols = 4
$estFrames = [math]::Min($MaxTiles, [math]::Max(1, [int][math]::Floor($safeDuration / $interval)))
$rows = [int][math]::Ceiling($estFrames / $cols)
$rateExpr = "1/" + $interval.ToString('0.###', $inv)
$fontFile = 'C\:/Windows/Fonts/consola.ttf'
$stamp = if (Test-Path -LiteralPath 'C:\Windows\Fonts\consola.ttf') {
    ",drawtext=fontfile='$fontFile':text='%{pts\:hms}':x=24:y=h-th-24:fontsize=h/28:fontcolor=white:box=1:boxcolor=black@0.7:boxborderw=12"
} else { '' }
$vfSheet = "fps=$rateExpr$stamp,scale=480:-1,tile=${cols}x${rows}:padding=6:margin=6:color=0x111111"

& ffmpeg -hide_banner -loglevel error -y -i $video -frames:v 1 -vf $vfSheet $contactSheet
$sheetExit = $LASTEXITCODE
$ErrorActionPreference = $prevEap

if ($sheetExit -ne 0 -or -not (Test-Path -LiteralPath $contactSheet)) {
    throw "No se pudo generar el contact sheet en $contactSheet"
}

$failures = New-Object System.Collections.Generic.List[string]
$warnings = New-Object System.Collections.Generic.List[string]

if ($ExpectWidth -gt 0 -and $ExpectHeight -gt 0 -and ([int]$vStream.width -ne $ExpectWidth -or [int]$vStream.height -ne $ExpectHeight)) {
    $failures.Add("Resolucion $($vStream.width)x$($vStream.height), se esperaba ${ExpectWidth}x${ExpectHeight}.")
}
if ($ExpectFps -gt 0 -and [math]::Abs($fps - $ExpectFps) -gt 0.01) {
    $failures.Add("FPS $fps, se esperaba $ExpectFps.")
}
if ($MinSec -gt 0 -and $duration -lt $MinSec) {
    $failures.Add(("Duracion {0:0.0} s por debajo de {1} s." -f $duration, $MinSec))
}
if ($MaxSec -gt 0 -and $duration -gt $MaxSec) {
    $failures.Add(("Duracion {0:0.0} s por encima de {1} s." -f $duration, $MaxSec))
}
if (-not $aStream) {
    $warnings.Add('Sin pista de audio.')
} else {
    if ($null -ne $loudI -and [math]::Abs($loudI - $TargetLufs) -gt $LufsTolerance) {
        $warnings.Add("Loudness integrado ($loudI LUFS) fuera de $TargetLufs +/- $LufsTolerance LUFS.")
    }
    if ($null -ne $truePeak -and $truePeak -gt $MaxTruePeak) {
        $failures.Add("True Peak ($truePeak dBTP) por encima de $MaxTruePeak dBTP.")
    }
    foreach ($s in $silences) {
        $warnings.Add("Silencio $($s.start)-$($s.end) s (>= ${SilenceMinSec} s).")
    }
}
foreach ($b in $blacks) {
    $warnings.Add("Tramo negro $($b.start)-$($b.end) s (si el fondo es oscuro a proposito, ignoralo).")
}
foreach ($f in $freezes) {
    $warnings.Add("Imagen congelada $($f.start)-$($f.end) s (>= ${FreezeMinSec} s sin cambio visible).")
}

$lumaSummary = $null
if ($MinAvgLuma -gt 0 -or $MaxDarkRunSec -gt 0) {
    $lumaTmp = [System.IO.Path]::GetTempFileName()
    try {
        $prevLumaEap = $ErrorActionPreference
        $ErrorActionPreference = 'Continue'
        & ffmpeg -hide_banner -loglevel error -y -i $video -an -vf "fps=1,scale=32:32,format=gray" -f rawvideo $lumaTmp 2>&1 | Out-Null
        $lumaExit = $LASTEXITCODE
        $ErrorActionPreference = $prevLumaEap
        if ($lumaExit -eq 0 -and (Test-Path -LiteralPath $lumaTmp)) {
            $bytes = [System.IO.File]::ReadAllBytes($lumaTmp)
            $frameSize = 1024
            $frameCount = [int][math]::Floor($bytes.Length / $frameSize)
            if ($frameCount -gt 0) {
                $totalSum = 0.0
                $darkFrames = 0
                $curDark = 0
                $maxDark = 0
                for ($fi = 0; $fi -lt $frameCount; $fi++) {
                    $offset = $fi * $frameSize
                    $sum = 0
                    for ($bi = 0; $bi -lt $frameSize; $bi++) {
                        $sum += $bytes[$offset + $bi]
                    }
                    $fMean = $sum / $frameSize
                    $totalSum += $fMean
                    if ($fMean -lt $DarkLumaThreshold) {
                        $darkFrames++
                        $curDark++
                        if ($curDark -gt $maxDark) { $maxDark = $curDark }
                    } else {
                        $curDark = 0
                    }
                }
                $avgLuma = [math]::Round($totalSum / $frameCount, 1)
                $darkPct = [math]::Round(($darkFrames * 100.0) / $frameCount, 1)
                $lumaSummary = [ordered]@{
                    avgLuma       = $avgLuma
                    darkFramesPct = $darkPct
                    maxDarkRunSec = $maxDark
                    darkThreshold = $DarkLumaThreshold
                }
                if ($MinAvgLuma -gt 0 -and $avgLuma -lt $MinAvgLuma) {
                    $warnings.Add("Brillo medio bajo ($avgLuma < $MinAvgLuma; en TV/YT Shorts hunde la retencion).")
                }
                if ($MaxDarkRunSec -gt 0 -and $maxDark -gt $MaxDarkRunSec) {
                    $warnings.Add("Tramo oscuro continuo de $maxDark s (luma < $DarkLumaThreshold, meta <= $MaxDarkRunSec s).")
                }
            }
        }
    } finally {
        if (Test-Path -LiteralPath $lumaTmp) { Remove-Item -LiteralPath $lumaTmp -Force -ErrorAction SilentlyContinue }
    }
}

$tempoSummary = $null
if ($RunTempo -and -not $NoTempo) {
    $tempoScript = Join-Path $PSScriptRoot 'tempo.py'
    $effectiveTail = if ($duration -gt ($TempoTail + 0.6)) { $TempoTail } else { 0.0 }
    if ((Test-Path -LiteralPath $tempoScript) -and $duration -ge 1.0 -and (Get-Command python -ErrorAction SilentlyContinue)) {
        $pacePath = Join-Path $OutDir 'pace.json'
        $prevTempoEap = $ErrorActionPreference
        $ErrorActionPreference = 'Continue'
        & python $tempoScript $video --tail $effectiveTail.ToString($inv) --out $pacePath 2>&1 | Out-Null
        $tempoCode = $LASTEXITCODE
        $ErrorActionPreference = $prevTempoEap
        if ($tempoCode -eq 0 -and (Test-Path -LiteralPath $pacePath)) {
            $paceData = Get-Content -LiteralPath $pacePath -Raw -Encoding UTF8 | ConvertFrom-Json
            $item = if ($paceData -is [System.Array]) { $paceData[0] } else { $paceData }
            if ($item) {
                $medPct = [math]::Round([double]$item.median_area * 100, 2)
                $quietPct = [math]::Round([double]$item.localized_fraction * 100, 2)
                $broadPct = [math]::Round([double]$item.broad_fraction * 100, 2)
                $tempoSummary = [ordered]@{
                    paceJson          = $pacePath
                    medianAreaPct     = $medPct
                    quietBodyPct      = $quietPct
                    broadMotionPct    = $broadPct
                    quietRunsCount    = @($item.quiet_runs).Count
                }
                if ($medPct -lt $TempoMinMedianPct) {
                    $warnings.Add("Actividad visual baja (tempo.py): mediana ${medPct}% < ${TempoMinMedianPct}%.")
                }
                if ($quietPct -gt $TempoMaxQuietPct) {
                    $warnings.Add("Tramos dormidos (tempo.py): ${quietPct}% del cuerpo con <1% cambio (meta <= ${TempoMaxQuietPct}%).")
                }
            }
        } else {
            $warnings.Add('No se pudo ejecutar tempo.py sobre el video.')
        }
    }
}

$verdict = if ($failures.Count -gt 0) { 'FAIL' } elseif ($warnings.Count -gt 0) { 'REVIEW' } else { 'PASS' }

$report = [ordered]@{
    video           = $video
    contactSheet    = $contactSheet
    checkedAt       = (Get-Date).ToString('o')
    verdict         = $verdict
    width           = [int]$vStream.width
    height          = [int]$vStream.height
    fps             = $fps
    durationSec     = [math]::Round($duration, 2)
    videoCodec      = $vStream.codec_name
    hasAudio        = ($null -ne $aStream)
    audioCodec      = $(if ($aStream) { $aStream.codec_name } else { $null })
    integratedLUFS  = $loudI
    truePeakDbFS    = $truePeak
    loudnessRangeLU = $loudRange
    silencesFound   = $silences.Count
    silences        = $silences.ToArray()
    blackSegments   = $blacks.Count
    blacks          = $blacks.ToArray()
    freezes         = $freezes.ToArray()
    luminance       = $lumaSummary
    tempo           = $tempoSummary
    failures        = $failures.ToArray()
    warnings        = $warnings.ToArray()
}

$report | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $reportPath -Encoding UTF8

Write-Output "QA $verdict -> $reportPath"
Write-Output ("Specs: {0}x{1} @ {2} fps | {3} s | LUFS: {4} | Peak: {5} dBTP | LRA: {6} LU | Silencios: {7} | Negros: {8} | Congelados: {9}{10}" -f `
    $report.width, $report.height, $report.fps, $report.durationSec, `
    $(if ($null -ne $loudI) { $loudI } else { 'n/a' }), `
    $(if ($null -ne $truePeak) { $truePeak } else { 'n/a' }), `
    $(if ($null -ne $loudRange) { $loudRange } else { 'n/a' }), `
    $silences.Count, $blacks.Count, $freezes.Count, `
    $(if ($lumaSummary) { " | Luma: $($lumaSummary.avgLuma) (osc. max: $($lumaSummary.maxDarkRunSec) s)" } else { '' }))
Write-Output "Contact sheet: $contactSheet"
foreach ($f in $failures) { Write-Output "  FALLO: $f" }
foreach ($w in $warnings) { Write-Output "  AVISO: $w" }
if ($Strict -and $failures.Count -gt 0) { exit 1 }
exit 0
