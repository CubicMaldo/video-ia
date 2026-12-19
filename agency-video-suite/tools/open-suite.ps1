[CmdletBinding()]
param([switch]$DryRun)

$ErrorActionPreference = 'Stop'

$apps = @(
    @{ Name = 'EffectCraft'; Exe = 'C:\Program Files\ArtCraft\EffectCraft\effectcraft.exe'; Args = @() },
    @{ Name = 'FigCraft';    Exe = 'C:\Program Files\ArtCraft\FigCraft\figcraft.exe';       Args = @() },
    @{ Name = 'FilmCraft';   Exe = 'C:\Program Files\ArtCraft\FilmCraft\filmcraft.exe';     Args = @('--control', '9878') }
)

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
Write-Output 'Recordatorio (suite sin Blender):'
Write-Output '  - FilmCraft: iniciado con --control 9878 (MCP bridge 127.0.0.1:9878).'
Write-Output '  - EffectCraft: bridge activo en el puerto 9877.'
Write-Output '  - FigCraft: permitir AI agents en Preferences > AI agents.'
