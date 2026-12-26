# Resolucion centralizada de binarios (Blender 4.5 / ArtCraft) y configuracion suite.json.

function Resolve-BlenderExe {
    param(
        [string]$PreferredMajorMinor = '4.5',
        [switch]$Required
    )

    if ($env:BLENDER -and (Test-Path -LiteralPath $env:BLENDER -PathType Leaf)) {
        return $env:BLENDER
    }

    $roots = @(
        "$env:LOCALAPPDATA\Programs\Blender Foundation",
        'C:\Program Files\Blender Foundation'
    )

    $candidates = New-Object System.Collections.Generic.List[object]
    foreach ($root in $roots) {
        if (-not (Test-Path -LiteralPath $root)) { continue }
        foreach ($exe in @(Get-ChildItem -LiteralPath $root -Depth 2 -Filter 'blender.exe' -File -ErrorAction SilentlyContinue)) {
            $folder = $exe.Directory.Name
            $ver = [version]'0.0.0'
            if ($folder -match '(\d+\.\d+(?:\.\d+)?)') {
                try { $ver = [version]$Matches[1] } catch {}
            }
            $isPref = $folder -like "*$PreferredMajorMinor*"
            $candidates.Add([pscustomobject]@{ Path = $exe.FullName; Preferred = $isPref; Version = $ver }) | Out-Null
        }
    }

    if ($candidates.Count -gt 0) {
        $best = $candidates |
            Sort-Object @{ Expression = 'Preferred'; Descending = $true }, @{ Expression = 'Version'; Descending = $true }, @{ Expression = 'Path'; Descending = $true } |
            Select-Object -First 1
        return $best.Path
    }

    $cmd = Get-Command blender -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }

    if ($Required) {
        throw "No se encontro blender.exe (esperado Blender $PreferredMajorMinor o variable BLENDER)."
    }
    return $null
}

function Resolve-ArtCraftExe {
    param(
        [Parameter(Mandatory = $true)]
        [ValidateSet('EffectCraft', 'FigCraft', 'FilmCraft')]
        [string]$App,

        [switch]$Cli,
        [switch]$Required
    )

    $baseDir = if ($env:ARTCRAFT_DIR) { $env:ARTCRAFT_DIR } else { 'C:\Program Files\ArtCraft' }
    $exeName = if ($Cli) { "$($App.ToLowerInvariant())-cli.exe" } else { "$($App.ToLowerInvariant()).exe" }
    $path = Join-Path (Join-Path $baseDir $App) $exeName

    if (Test-Path -LiteralPath $path -PathType Leaf) {
        return $path
    }
    if ($Required) {
        throw "No se encontro $App en $path (puedes ajustar ARTCRAFT_DIR)."
    }
    return $path
}

function Get-SuiteConfig {
    param(
        [Parameter(Mandatory = $true)]
        [string]$StartPath
    )

    try {
        $cur = (Resolve-Path -LiteralPath $StartPath -ErrorAction Stop).Path
    } catch {
        $cur = $StartPath
    }
    if (Test-Path -LiteralPath $cur -PathType Leaf) {
        $cur = Split-Path -Parent $cur
    }

    while (-not [string]::IsNullOrWhiteSpace($cur)) {
        $cfgPath = Join-Path $cur 'suite.json'
        if (Test-Path -LiteralPath $cfgPath -PathType Leaf) {
            return (Get-Content -LiteralPath $cfgPath -Raw -Encoding UTF8 | ConvertFrom-Json)
        }
        $parent = Split-Path -Parent $cur
        if ($parent -eq $cur) { break }
        $cur = $parent
    }
    return $null
}
