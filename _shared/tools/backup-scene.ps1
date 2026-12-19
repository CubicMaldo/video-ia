[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Path,

    [string]$BackupDir = ''
)

$ErrorActionPreference = 'Stop'

if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
    throw "No se encontro el archivo: $Path"
}

$resolved = (Resolve-Path -LiteralPath $Path).Path
$item = Get-Item -LiteralPath $resolved

if ([string]::IsNullOrWhiteSpace($BackupDir)) {
    $BackupDir = Join-Path $item.DirectoryName '_backups'
}

if (-not (Test-Path -LiteralPath $BackupDir)) {
    New-Item -ItemType Directory -Path $BackupDir -Force | Out-Null
}

$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$destName = "{0}_{1}{2}" -f $item.BaseName, $stamp, $item.Extension
$destPath = Join-Path $BackupDir $destName

Copy-Item -LiteralPath $resolved -Destination $destPath -Force
Write-Output $destPath
