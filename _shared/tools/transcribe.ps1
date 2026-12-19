[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$AudioPath,

    [string]$Out = '',

    [ValidateSet('parakeet', 'whisper')]
    [string]$Asr = 'whisper',

    [ValidateSet('gpu', 'cpu')]
    [string]$Device = 'gpu',

    [string]$Language = '',

    [string]$Text = '',

    [switch]$Clean,

    [switch]$NoClean,

    [switch]$SnapOnsets,

    [switch]$Speakers
)

$ErrorActionPreference = 'Stop'

$saDir = 'C:\Users\Maldonado\Documents\Projects\video-ia\studio-motor-video\workers\audio'
$saPy  = Join-Path $saDir '.venv\Scripts\python.exe'
$saCli = Join-Path $saDir 'cli.py'

if (-not (Test-Path -LiteralPath $saPy)) {
    throw "No se encontro el venv de studio-audio: $saPy"
}
if (-not (Test-Path -LiteralPath $AudioPath -PathType Leaf)) {
    throw "No se encontro el audio: $AudioPath"
}

$resolvedAudio = (Resolve-Path -LiteralPath $AudioPath).Path
$cliArgs = @($saCli, 'transcribe', $resolvedAudio, '--asr', $Asr, '--device', $Device)

if (-not [string]::IsNullOrWhiteSpace($Out))      { $cliArgs += @('--out', $Out) }
if (-not [string]::IsNullOrWhiteSpace($Language)) { $cliArgs += @('--language', $Language) }
if (-not [string]::IsNullOrWhiteSpace($Text))     { $cliArgs += @('--text', (Resolve-Path -LiteralPath $Text).Path) }
if ($Clean)      { $cliArgs += '--clean' }
if ($NoClean)    { $cliArgs += '--no-clean' }
if ($SnapOnsets) { $cliArgs += '--snap-onsets' }
if ($Speakers)   { $cliArgs += '--speakers' }

& $saPy @cliArgs
exit $LASTEXITCODE
