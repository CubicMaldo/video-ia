[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^[a-z0-9][a-z0-9-]*$')]
    [string]$Name,

    [string]$Kicker = 'AUDITORÍA · PRIMER PANTALLAZO',

    [ValidateRange(10, 180)]
    [double]$Duration = 22,

    [switch]$SyncKit
)

$ErrorActionPreference = 'Stop'
$SuiteRoot = Split-Path -Parent $PSScriptRoot
$Template = Join-Path $SuiteRoot 'episodes\_template'
$KitAssets = Join-Path $SuiteRoot 'assets\hud-templates\agency-kit\assets'
$EpDir = Join-Path $SuiteRoot "episodes\$Name"
$Motion = Join-Path $EpDir 'motion'
$inv = [System.Globalization.CultureInfo]::InvariantCulture

function Copy-Kit {
    $dst = Join-Path $Motion 'assets'
    New-Item -ItemType Directory -Force -Path (Join-Path $dst 'fonts') | Out-Null
    Copy-Item -LiteralPath (Join-Path $KitAssets 'kit.css') -Destination $dst -Force
    Copy-Item -LiteralPath (Join-Path $KitAssets 'kit.js') -Destination $dst -Force
    Copy-Item -LiteralPath (Join-Path $KitAssets 'motion-kit.css') -Destination $dst -Force
    Copy-Item -LiteralPath (Join-Path $KitAssets 'motion-kit.js') -Destination $dst -Force
    Copy-Item -Path (Join-Path $KitAssets 'fonts\*') -Destination (Join-Path $dst 'fonts') -Force
}

if ($SyncKit) {
    if (-not (Test-Path -LiteralPath $Motion)) { throw "No existe $Motion" }
    Copy-Kit
    Write-Output "Kit sincronizado en $Motion\assets (kit.css, kit.js, motion-kit.css, motion-kit.js, fonts)."
    exit 0
}

if (Test-Path -LiteralPath $EpDir) {
    throw "Ya existe episodes\$Name. Usa otro nombre o -SyncKit para refrescar el kit."
}

Copy-Item -LiteralPath $Template -Destination $EpDir -Recurse
Copy-Kit

$fmt = { param($v) ([double]$v).ToString('0.###', $inv) }
$tokens = @{
    '__EP__'            = $Name
    '__EP_UPPER__'      = $Name.ToUpperInvariant()
    '__KICKER__'        = $Kicker
    '__D__'             = & $fmt $Duration
    '__BODY_DUR__'      = & $fmt ($Duration - 8)
    '__PAYOFF_START__'  = & $fmt ($Duration - 5)
    '__CTA_AT__'        = & $fmt ($Duration - 3.2)
}
$utf8 = New-Object System.Text.UTF8Encoding($false)
Get-ChildItem -LiteralPath $Motion -Recurse -File | Where-Object { $_.Extension -in @('.html', '.json') } | ForEach-Object {
    $text = [System.IO.File]::ReadAllText($_.FullName, $utf8)
    foreach ($k in $tokens.Keys) { $text = $text.Replace($k, $tokens[$k]) }
    [System.IO.File]::WriteAllText($_.FullName, $text, $utf8)
}

$left = @(Get-ChildItem -LiteralPath $Motion -Recurse -File | Where-Object { $_.Extension -in @('.html', '.json') } | Select-String -Pattern '__[A-Z_]+__' -List)
if ($left.Count -gt 0) { throw "Quedaron placeholders sin reemplazar: $($left.Path -join ', ')" }

Write-Output "Episodio creado: $EpDir"
Write-Output "  1. Metodo SCRIPT: brief.md -> script.md -> facts.md"
Write-Output "  2. Escenas: motion\compositions\*.html (kit: assets\kit.css + window.K de kit.js)"
Write-Output "  3. Sonido: motion\cues.json (buscar con: node ..\_shared\tools\sfx-find.mjs <palabra> --free)"
Write-Output "  4. Render + master + QA: .\tools\render-episode.ps1 -Name $Name"
