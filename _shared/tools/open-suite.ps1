[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$SuiteRoot,
    [switch]$OnlyArtCraft,
    [string[]]$Only,
    [switch]$DryRun
)

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'paths.ps1')

$token = [Environment]::GetEnvironmentVariable('FILMCRAFT_CONTROL_TOKEN', 'User')
if ($token -notmatch '^[0-9a-fA-F]{64}$') {
    throw 'FILMCRAFT_CONTROL_TOKEN (User) debe tener 64 caracteres hex; sin el, FilmCraft desactiva el bridge 9878.'
}
$env:FILMCRAFT_CONTROL_TOKEN = $token

$suiteRoot = (Resolve-Path -LiteralPath $SuiteRoot).Path
$Only = @($Only -split ',' | Where-Object { $_ })

foreach ($config in Get-ChildItem -Path "$suiteRoot\.mcp.json", "$suiteRoot\.agents\plugins\*\mcp_config.json" -Force -ErrorAction SilentlyContinue) {
    $figcraft = (Get-Content -LiteralPath $config.FullName -Raw | ConvertFrom-Json).mcpServers.figcraft
    if ($figcraft -and $figcraft.args -notcontains '--attach') {
        throw "$($config.FullName): figcraft debe usar 'mcp --attach 9879'; cualquier otro modo puede abrir FigCraft solo."
    }
}

$apps = @(
    @{ Name = 'EffectCraft'; Exe = (Resolve-ArtCraftExe -App EffectCraft); Args = @('--control', '9877') },
    @{ Name = 'FigCraft';    Exe = (Resolve-ArtCraftExe -App FigCraft);    Args = @('--control', '9879', '--automation-read-root', $suiteRoot, '--automation-write-root', $suiteRoot) },
    @{ Name = 'FilmCraft';   Exe = (Resolve-ArtCraftExe -App FilmCraft);   Args = @('--control', '9878') }
)

if (-not $OnlyArtCraft) {
    $blenderExe = Resolve-BlenderExe
    $apps += @{
        Name = 'Blender 4.5'
        Exe  = $(if ($blenderExe) { $blenderExe } else { 'blender.exe' })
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
