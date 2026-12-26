#Requires -Version 5.1
<#
.SYNOPSIS
  Busca y extrae assets vanilla de Minecraft (texturas y sonidos) de la instalacion
  local de Prism Launcher, con nombres reales. Las texturas se escalan siempre con
  vecino mas cercano (pixel nitido) para poder trabajarlas en video.

.DESCRIPTION
  Fuente: client jar de Prism (texturas) + assets/objects (sonidos, via indice).
  No descarga nada de internet. Uso interno para agentes y para el montaje.

  Modos:
    -Find <regex>   lista coincidencias (texturas, sonidos y eventos de sonido)
    -Get  <regex>   copia las coincidencias a -Out

  Texturas -> <Out>/textures/<ruta original>.png, escaladas x -Scale (def. 16).
              Se respeta -MaxSize como lado maximo (def. 2048) para no generar gigantes.
  Sonidos  -> <Out>/sounds/<ruta original>.ogg (o .wav con -ToWav, requiere ffmpeg).
  Eventos  -> si el regex coincide con un evento (ej. entity.creeper.primed) se copian
              sus archivos reales de sonido.

.PARAMETER Kind
  texture | sound | all (def.). Filtra tanto -Find como -Get.

.PARAMETER Version
  Version de Minecraft de Prism (def.: la mas reciente instalada).

.EXAMPLE
  .\tools\mc-assets.ps1 -Find 'creeper'
  .\tools\mc-assets.ps1 -Get 'item/diamond_sword$' -Out assets/mc -Scale 32
  .\tools\mc-assets.ps1 -Get 'entity\.creeper\.primed' -Kind sound -Out episodes/x/sfx -ToWav
#>
[CmdletBinding(DefaultParameterSetName = 'Find')]
param(
  [Parameter(ParameterSetName = 'Find', Mandatory)][string]$Find,
  [Parameter(ParameterSetName = 'Get', Mandatory)][string]$Get,
  [Parameter(ParameterSetName = 'Get')][string]$Out = 'assets/mc',
  [Parameter(ParameterSetName = 'Get')][int]$Scale = 16,
  [Parameter(ParameterSetName = 'Get')][int]$MaxSize = 2048,
  [Parameter(ParameterSetName = 'Get')][switch]$ToWav,
  [ValidateSet('texture', 'sound', 'all')][string]$Kind = 'all',
  [string]$Version,
  [string]$PrismRoot = (Join-Path $env:APPDATA 'PrismLauncher')
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression.FileSystem
Add-Type -AssemblyName System.Drawing

$pattern = if ($PSCmdlet.ParameterSetName -eq 'Get') { $Get } else { $Find }

if (-not $Version) {
  $Version = Get-ChildItem (Join-Path $PrismRoot 'libraries\com\mojang\minecraft') -Directory |
    Where-Object { $_.Name -match '^\d+(\.\d+){1,3}$' } |
    Sort-Object { [version]$_.Name } -Descending | Select-Object -First 1 -ExpandProperty Name
  if (-not $Version) { throw "No hay versiones de Minecraft en $PrismRoot" }
}
$jar = Join-Path $PrismRoot "libraries\com\mojang\minecraft\$Version\minecraft-$Version-client.jar"
if (-not (Test-Path $jar)) { throw "No existe el jar: $jar" }
$meta = Get-Content (Join-Path $PrismRoot "meta\net.minecraft\$Version.json") -Raw | ConvertFrom-Json
$index = (Get-Content (Join-Path $PrismRoot "assets\indexes\$($meta.assetIndex.id).json") -Raw | ConvertFrom-Json).objects
$objDir = Join-Path $PrismRoot 'assets\objects'

function Get-ObjectPath($key) {
  $o = $index.PSObject.Properties[$key]
  if (-not $o) { return $null }
  $h = $o.Value.hash
  Join-Path $objDir "$($h.Substring(0,2))\$h"
}

# Eventos de sonido: nombre -> rutas de archivo (variantes numeradas incluidas)
$soundKeys = @($index.PSObject.Properties.Name | Where-Object { $_ -like 'minecraft/sounds/*.ogg' })
$soundSet = [System.Collections.Generic.HashSet[string]]::new([string[]]$soundKeys)
$byBase = @{}
foreach ($k in $soundKeys) {
  $b = $k -replace '\d*\.ogg$', ''
  if (-not $byBase.ContainsKey($b)) { $byBase[$b] = [System.Collections.Generic.List[string]]::new() }
  $byBase[$b].Add($k)
}
$events = @{}
$sj = Get-ObjectPath 'minecraft/sounds.json'
if ($sj) {
  $sounds = Get-Content $sj -Raw | ConvertFrom-Json
  foreach ($ev in $sounds.PSObject.Properties) {
    $files = [System.Collections.Generic.List[string]]::new()
    foreach ($s in @($ev.Value.sounds)) {
      if ($s -isnot [string] -and $s.type -eq 'event') { continue }
      $n = if ($s -is [string]) { $s } else { $s.name }
      if (-not $n) { continue }
      $key = 'minecraft/sounds/' + ($n -replace '^minecraft:', '')
      if ($soundSet.Contains("$key.ogg")) { $files.Add("$key.ogg") }
      elseif ($byBase.ContainsKey($key)) { $files.AddRange($byBase[$key]) }
    }
    if ($files.Count) { $events[$ev.Name] = @($files | Select-Object -Unique) }
  }
}

$zip = [System.IO.Compression.ZipFile]::OpenRead($jar)
try {
  $results = [System.Collections.Generic.List[object]]::new()

  if ($Kind -ne 'sound') {
    foreach ($e in $zip.Entries) {
      if ($e.FullName -like 'assets/minecraft/textures/*.png') {
        $n = ($e.FullName -replace '^assets/minecraft/textures/', '') -replace '\.png$', ''
        if ($n -match $pattern) {
          $obj = [pscustomobject]@{ Kind = 'texture'; Name = $n; Files = 1; Entry = $e }
          [void]$results.Add($obj)
        }
      }
    }
  }
  if ($Kind -ne 'texture') {
    foreach ($k in $events.Keys) {
      if ($k -match $pattern) { [void]$results.Add([pscustomobject]@{ Kind = 'event'; Name = $k; Files = $events[$k].Count; Entry = $events[$k] }) }
    }
    foreach ($k in $soundKeys) {
      $n = $k -replace '^minecraft/sounds/', '' -replace '\.ogg$', ''
      if ($n -match $pattern) { [void]$results.Add([pscustomobject]@{ Kind = 'sound'; Name = $n; Files = 1; Entry = @($k) }) }
    }
  }

  if ($PSCmdlet.ParameterSetName -eq 'Find') {
    Write-Host "Minecraft $Version | $($results.Count) coincidencias" -ForegroundColor Cyan
    $results | Select-Object Kind, Name, Files | Sort-Object Kind, Name
    return
  }

  if (-not $results.Count) { Write-Warning "Sin coincidencias para '$pattern' en Minecraft $Version"; return }
  $outRoot = if ([System.IO.Path]::IsPathRooted($Out)) { $Out } else { Join-Path (Get-Location) $Out }
  $copied = 0

  foreach ($r in $results) {
    if ($r.Kind -eq 'texture') {
      $dest = Join-Path $outRoot "textures\$($r.Name).png"
      New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
      $stream = $r.Entry.Open()
      $src = [System.Drawing.Image]::FromStream($stream)
      try {
        $f = [math]::Max(1, [math]::Min($Scale, [math]::Floor($MaxSize / [math]::Max($src.Width, $src.Height))))
        $bmp = New-Object System.Drawing.Bitmap ($src.Width * $f), ($src.Height * $f), ([System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
        $g = [System.Drawing.Graphics]::FromImage($bmp)
        $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::NearestNeighbor
        $g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::Half
        $g.CompositingMode = [System.Drawing.Drawing2D.CompositingMode]::SourceCopy
        $g.DrawImage($src, 0, 0, $bmp.Width, $bmp.Height)
        $bmp.Save($dest, [System.Drawing.Imaging.ImageFormat]::Png)
        $g.Dispose(); $bmp.Dispose()
      } finally { $src.Dispose(); $stream.Dispose() }
      $copied++
    }
    else {
      $sub = if ($r.Kind -eq 'event') { $r.Name -replace '\.', '_' } else { $null }
      foreach ($k in $r.Entry) {
        $obj = Get-ObjectPath $k
        if (-not $obj -or -not (Test-Path $obj)) { Write-Warning "Falta el objeto de $k"; continue }
        $rel = $k -replace '^minecraft/sounds/', ''
        $dest = if ($sub) { Join-Path $outRoot "sounds\events\$sub\$(Split-Path $rel -Leaf)" } else { Join-Path $outRoot "sounds\$rel" }
        New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
        if ($ToWav) {
          $dest = [System.IO.Path]::ChangeExtension($dest, '.wav')
          & ffmpeg -hide_banner -loglevel error -y -i $obj $dest
          if ($LASTEXITCODE) { Write-Warning "ffmpeg fallo con $k"; continue }
        } else { Copy-Item $obj $dest -Force }
        $copied++
      }
    }
  }
  Write-Host "Minecraft $Version | $copied archivos -> $outRoot" -ForegroundColor Green
}
finally { $zip.Dispose() }
