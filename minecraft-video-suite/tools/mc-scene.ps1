[CmdletBinding()]
param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$SceneArgs
)

$ErrorActionPreference = 'Stop'

# Reutiliza el Java 25 de Prism Launcher (evita descargar otro JDK)
$prismJava25 = Join-Path $env:APPDATA 'PrismLauncher\java\java-runtime-epsilon'
if ((Test-Path -LiteralPath (Join-Path $prismJava25 'bin\java.exe')) -and -not $env:JAVA_HOME) {
    $env:JAVA_HOME = $prismJava25
}

$scenePy = Join-Path (Split-Path -Parent $PSScriptRoot) '.agents\skills\mc-explainer\engine\tools\scene.py'
if (-not (Test-Path -LiteralPath $scenePy)) {
    throw "No se encontro scene.py en $scenePy"
}

& python $scenePy @SceneArgs
exit $LASTEXITCODE
