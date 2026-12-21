[CmdletBinding()]
param(
    [switch]$OnlyArtCraft,
    [string[]]$Only,
    [switch]$DryRun
)

$ErrorActionPreference = 'Stop'

$token = [Environment]::GetEnvironmentVariable('FILMCRAFT_CONTROL_TOKEN', 'User')
if ($token -notmatch '^[0-9a-fA-F]{64}$') {
    throw 'FILMCRAFT_CONTROL_TOKEN (User) debe tener 64 caracteres hex; sin el, FilmCraft desactiva el bridge 9878.'
}
$env:FILMCRAFT_CONTROL_TOKEN = $token

$suiteRoot = Split-Path -Parent $PSScriptRoot

$apps = @(
    @{ Name = 'EffectCraft'; Exe = 'C:\Program Files\ArtCraft\EffectCraft\effectcraft.exe'; Args = @('--control', '9877') },
    @{ Name = 'FigCraft';    Exe = 'C:\Program Files\ArtCraft\FigCraft\figcraft.exe';       Args = @('--control', '9879', '--automation-read-root', $suiteRoot, '--automation-write-root', $suiteRoot) },
    @{ Name = 'FilmCraft';   Exe = 'C:\Program Files\ArtCraft\FilmCraft\filmcraft.exe';     Args = @('--control', '9878') }
)

if (-not $OnlyArtCraft) {
    $apps += @{
        Name = 'Blender 4.5'
        Exe  = 'C:\Users\Maldonado\AppData\Local\Programs\Blender Foundation\blender-4.5.18-windows-x64\blender.exe'
        Args = @()
    }
}

if ($Only) { $apps = $apps | Where-Object { $Only -contains $_.Name } }

foreach ($app in $apps) {
    if (-not (Test-Path -LiteralPath $app.Exe)) {
        Write-Warning "No se encontro $($app.Name): $($app.Exe)"
        continue
    }
    if ($DryRun) {
        $argStr = if ($app.Args.Count -gt 0) { ' ' + ($app.Args -join ' ') } else { '' }
        Write-Output "[DryRun] $($app.Name): `"$($app.Exe)`"$argStr"
    } else {
        if ($app.Args.Count -gt 0) {
            Start-Process -FilePath $app.Exe -ArgumentList $app.Args | Out-Null
        } else {
            Start-Process -FilePath $app.Exe | Out-Null
        }
        Write-Output "Abriendo $($app.Name)..."
    }
}

Write-Output ''
Write-Output 'Recordatorio:'
Write-Output '  - FilmCraft: iniciado con --control 9878 (MCP bridge 127.0.0.1:9878).'
Write-Output '  - EffectCraft: iniciado con --control 9877 (MCP bridge 9877).'
Write-Output '  - FigCraft: iniciado con --control 9879 y roots = suite; asegurate de permitir AI agents en Preferences > AI agents.'
if (-not $OnlyArtCraft) {
    Write-Output '  - Blender: abre View3D > Sidebar > MCP for Blender y pulsa conectar.'
}
