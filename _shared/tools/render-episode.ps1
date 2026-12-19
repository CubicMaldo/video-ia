[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$EpisodeDir,

    [ValidateSet('draft', 'standard', 'high', 'delivery')]
    [string]$Quality = 'delivery',

    [int]$Fps = 30,

    [int]$Width = 1080,

    [int]$Height = 1920,

    [double]$TargetLufs = -14.0,

    [double]$MaxTruePeak = -1.5,

    [switch]$SkipCues,

    [switch]$AllowCheckErrors
)

$ErrorActionPreference = 'Stop'
$Tools = $PSScriptRoot
$ep = (Resolve-Path -LiteralPath $EpisodeDir).Path
$name = Split-Path -Leaf $ep
$motion = Join-Path $ep 'motion'
$raw = Join-Path $ep "edit\${name}_raw.mp4"
$final = Join-Path $ep "exports\$name.mp4"
$cli = Join-Path (Split-Path -Parent $Tools) 'skills\hyperframes\scripts\plugin-cli.mjs'

if (-not (Test-Path -LiteralPath (Join-Path $motion 'index.html'))) {
    throw "No existe $motion\index.html"
}
foreach ($d in @('edit', 'exports')) {
    New-Item -ItemType Directory -Force -Path (Join-Path $ep $d) | Out-Null
}

function Step([string]$label) { Write-Output ''; Write-Output "== $label" }

$sw = [System.Diagnostics.Stopwatch]::StartNew()

if (-not $SkipCues -and (Test-Path -LiteralPath (Join-Path $motion 'cues.json'))) {
    Step '1/5 SFX desde cues.json'
    & node (Join-Path $Tools 'sfx-cues.mjs') $motion
    if ($LASTEXITCODE -ne 0) { throw 'sfx-cues fallo: corrige cues.json.' }
} else {
    Step '1/5 SFX (sin cues.json, se usa el audio escrito en index.html)'
}

Step '2/5 hyperframes check'
& node (Join-Path $Tools 'hf-check.mjs') $motion
if ($LASTEXITCODE -ne 0 -and -not $AllowCheckErrors) { throw 'hyperframes check con errores. Corrige o usa -AllowCheckErrors.' }

Step "3/5 render ($Quality, $Fps fps)"
Push-Location $motion
try {
    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    & node $cli render -q $Quality --fps $Fps -o $raw 2>&1 | ForEach-Object { "$_" } | Where-Object { $_ -match 'rendered in|error|Error' }
    $code = $LASTEXITCODE
    $ErrorActionPreference = $prev
} finally {
    Pop-Location
}
if ($code -ne 0 -or -not (Test-Path -LiteralPath $raw)) { throw "El render fallo (exit $code)." }

Step '4/5 master de audio'
& (Join-Path $Tools 'master-audio.ps1') -InputPath $raw -OutputPath $final -TargetLufs $TargetLufs -MaxTruePeak $MaxTruePeak
$masterCode = $LASTEXITCODE
if ($masterCode -eq 1) { throw 'master-audio fallo.' }

Step '5/5 QA'
& (Join-Path $Tools 'qa-export.ps1') -VideoPath $final -ExpectWidth $Width -ExpectHeight $Height -ExpectFps $Fps -TargetLufs $TargetLufs -MaxTruePeak ([math]::Max($MaxTruePeak, -1.0)) -Strict
$qaCode = $LASTEXITCODE

Write-Output ''
Write-Output ("Listo en {0:0} s -> {1}" -f $sw.Elapsed.TotalSeconds, $final)
Write-Output "Siguiente: video-jury con $ep\qa\report.json y contact-sheet.jpg"
if (Test-Path -LiteralPath (Join-Path $ep 'credits.txt')) {
    Write-Output "Creditos de SFX: $ep\credits.txt"
}
if ($qaCode -ne 0) { exit $qaCode }
exit 0
