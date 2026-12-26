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
. (Join-Path $Tools 'paths.ps1')
$ep = (Resolve-Path -LiteralPath $EpisodeDir).Path
$suiteCfg = Get-SuiteConfig -StartPath $ep
if ($suiteCfg) {
    if (-not $PSBoundParameters.ContainsKey('Fps') -and $suiteCfg.fps) { $Fps = [int]$suiteCfg.fps }
    if (-not $PSBoundParameters.ContainsKey('Width') -and $suiteCfg.width) { $Width = [int]$suiteCfg.width }
    if (-not $PSBoundParameters.ContainsKey('Height') -and $suiteCfg.height) { $Height = [int]$suiteCfg.height }
    if (-not $PSBoundParameters.ContainsKey('TargetLufs') -and $null -ne $suiteCfg.targetLufs) { $TargetLufs = [double]$suiteCfg.targetLufs }
    if (-not $PSBoundParameters.ContainsKey('MaxTruePeak') -and $null -ne $suiteCfg.maxTruePeak) { $MaxTruePeak = [double]$suiteCfg.maxTruePeak }
}
$name = Split-Path -Leaf $ep
$motion = Join-Path $ep 'motion'
$raw = Join-Path $ep "edit\${name}_raw.mp4"
$draft = $Quality -eq 'draft'
$final = Join-Path $ep "exports\$(if ($draft) { "borrador-$name" } else { $name }).mp4"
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
if ($draft -and -not (& ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 $raw)) {
    Copy-Item -LiteralPath $raw -Destination $final -Force
    Write-Output 'Borrador sin sonido: no hay nada que masterizar.'
} else {
    & (Join-Path $Tools 'master-audio.ps1') -InputPath $raw -OutputPath $final -TargetLufs $TargetLufs -MaxTruePeak $MaxTruePeak
    if ($LASTEXITCODE -eq 1) { throw 'master-audio fallo.' }
}
if ($draft) {
    Write-Output ("Borrador listo en {0:0} s -> {1} (QA solo en el export final)" -f $sw.Elapsed.TotalSeconds, $final)
    exit 0
}

Step '5/5 QA'
& (Join-Path $Tools 'qa-export.ps1') -VideoPath $final -ExpectWidth $Width -ExpectHeight $Height -ExpectFps $Fps -TargetLufs $TargetLufs -MaxTruePeak $MaxTruePeak -Strict
$qaCode = $LASTEXITCODE

Write-Output ''
Write-Output ("Listo en {0:0} s -> {1}" -f $sw.Elapsed.TotalSeconds, $final)
Write-Output "Siguiente: video-jury con $ep\qa\report.json y contact-sheet.jpg"
if (Test-Path -LiteralPath (Join-Path $ep 'credits.txt')) {
    Write-Output "Creditos de SFX: $ep\credits.txt"
}
if ($qaCode -ne 0) { exit $qaCode }
exit 0
