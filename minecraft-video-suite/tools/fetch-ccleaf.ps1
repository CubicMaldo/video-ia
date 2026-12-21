#Requires -Version 5.1
<#
.SYNOPSIS
  Descarga referencias de plantillas de ccLeaf (app.ccleaf.com) para estudiarlas y
  recrear animaciones propias. Una carpeta por plantilla con el video completo + una
  nota legible de que es customizable. Solo uso local (ver references/README.md).

.DESCRIPTION
  El token JWT se lee de $env:CCLEAF_TOKEN o del parametro -Token. Para obtenerlo:
  abre app.ccleaf.com logueado y en la consola del navegador ejecuta:
    JSON.parse(localStorage['cc-auth-storage']).state.token
  El token caduca; pasalo de nuevo cuando toque. No se guarda en disco.

  Los mp4 viven en un CDN publico (assets.ccleaf.com) y no necesitan token;
  el esquema de customizacion si requiere token (api.ccleaf.com).

  Salida por plantilla en <OutDir>/<id>-<slug>/:
    preview.mp4       video completo de la animacion
    thumb.mp4         loop corto
    template.json     esquema crudo de ccLeaf
    customizacion.md  que se modifica (campos, tipo, valor por defecto) + specs

.EXAMPLE
  $env:CCLEAF_TOKEN='eyJ...'; .\tools\fetch-ccleaf.ps1 -Max 3
  .\tools\fetch-ccleaf.ps1 -Token 'eyJ...'            # todas las de Minecraft
  .\tools\fetch-ccleaf.ps1 -SkipVideos                # solo specs + notas
#>
[CmdletBinding()]
param(
  [string]$Token = $env:CCLEAF_TOKEN,
  [int]$Subcategory = 33,                              # 33 = Minecraft (hija de Gaming)
  [string]$OutDir = "references/ccleaf/minecraft",
  [int]$Max = 0,                                       # 0 = todas
  [switch]$SkipVideos,                                 # no bajar mp4, solo specs
  [switch]$ThumbsOnly                                  # bajar solo el loop corto, no el preview grande
)

$ErrorActionPreference = 'Stop'
if (-not $Token) { throw "Falta el token. Pasalo con -Token o `$env:CCLEAF_TOKEN. Ver: Get-Help .\tools\fetch-ccleaf.ps1 -Detailed" }

$api = 'https://api.ccleaf.com/api/v2/catalog/items'
$hdr = @{ Authorization = "Bearer $Token"; Accept = 'application/json' }

$root = Join-Path (Get-Location) $OutDir
New-Item -ItemType Directory -Force -Path $root | Out-Null

function Write-Utf8NoBom([string]$path, [string]$text) {
  [System.IO.File]::WriteAllText($path, $text, (New-Object System.Text.UTF8Encoding $false))
}

function Get-Slug([string]$s) {
  if (-not $s) { return 'item' }
  ($s.ToLower() -replace '[^a-z0-9]+', '-').Trim('-')
}

function Save-Url([string]$url, [string]$dest) {
  if (-not $url) { return $false }
  if (Test-Path $dest) { return $true }                # idempotente
  try { Invoke-WebRequest -Uri $url -OutFile $dest -UseBasicParsing; return $true }
  catch { Write-Warning "  ! no se pudo bajar $url : $($_.Exception.Message)"; return $false }
}

# Animacion base de una variante (cacheada: varias variantes comparten base)
$script:baseCache = @{}
function Get-BaseAnimation($id) {
  if (-not $id) { return $null }
  if ($script:baseCache.ContainsKey($id)) { return $script:baseCache[$id] }
  $a = $null
  try { $d = Invoke-RestMethod -Uri "https://api.ccleaf.com/api/v1/animations/$id" -Headers $hdr; $a = if ($d.data) { $d.data } else { $d } } catch {}
  $script:baseCache[$id] = $a
  return $a
}

# Capas que son campos reales de usuario (no grupos de control internos)
function Get-EditableFields($tpl) {
  @($tpl.json_data | Where-Object { $_.showInEditor -and $_.name -and $_.name -notmatch 'Controls' })
}

function Get-KindLabel($f) {
  if ("$($f.name)" -match '^Toggle') { return 'Interruptor on/off' }
  switch -regex ("$($f.type)") {
    'color'    { return 'Color' }
    '^text$'   { return 'Texto' }
    '^image'   { return 'Imagen / media' }
    '^effect$' { return 'Efecto / parametro' }
    default    { return "$($f.type)" }
  }
}

function Format-Customization($it, $tpl, $fields, $variantOf) {
  $sb = [System.Text.StringBuilder]::new()
  [void]$sb.AppendLine("# $($it.name)")
  [void]$sb.AppendLine('')
  if ($it.description) { [void]$sb.AppendLine($it.description); [void]$sb.AppendLine('') }
  if ($variantOf) { [void]$sb.AppendLine("- **Variante de:** $variantOf") }
  if ($tpl) { [void]$sb.AppendLine("- **Resolucion:** $($tpl.resolution)  -  **FPS:** $($tpl.frame_rate)  -  **Duracion:** $($tpl.animation_length)s") }
  $cats = (@($it.categories | ForEach-Object { $_.slug }) + @($it.subcategories | ForEach-Object { $_.slug })) -join ', '
  [void]$sb.AppendLine("- **Categorias:** $cats")
  $tags = @($it.tags | ForEach-Object { $_.slug }) -join ', '
  if ($tags) { [void]$sb.AppendLine("- **Tags:** $tags") }
  [void]$sb.AppendLine('')
  [void]$sb.AppendLine('## Que es customizable')
  [void]$sb.AppendLine('')
  [void]$sb.AppendLine('| Campo | Tipo | Valor por defecto |')
  [void]$sb.AppendLine('| --- | --- | --- |')
  foreach ($f in $fields) {
    $def = "$($f.value)" -replace '\r?\n', ' ' -replace '\|', '\|'
    if ($def.Length -gt 70) { $def = $def.Substring(0, 67) + '...' }
    [void]$sb.AppendLine("| $($f.name) | $(Get-KindLabel $f) | $def |")
  }
  $sb.ToString()
}

# 1) Paginar el catalogo (cursor-based) hasta agotar o llegar a -Max
$items = [System.Collections.Generic.List[object]]::new()
$cursor = $null
$total = $null
do {
  $qs = "types=animation,variant&subcategories=$Subcategory&sort=newest&limit=100"
  if ($cursor) { $qs += "&cursor=$([uri]::EscapeDataString($cursor))" }
  $resp = Invoke-RestMethod -Uri "${api}?$qs" -Headers $hdr
  foreach ($it in $resp.data) { [void]$items.Add($it) }
  if (-not $total) { $total = $resp.pagination.total }
  $cursor = if ($resp.pagination.has_more) { $resp.pagination.next_cursor } else { $null }
  Write-Host ("Catalogo: {0}/{1}" -f $items.Count, $total)
  if ($Max -gt 0 -and $items.Count -ge $Max) { break }
} while ($cursor)

if ($Max -gt 0 -and $items.Count -gt $Max) { $items = $items.GetRange(0, $Max) }
Write-Host ("Procesando {0} items -> {1}" -f $items.Count, $root) -ForegroundColor Cyan

# 2) Por cada plantilla: su propia carpeta con video + nota de customizacion
$manifest = [System.Collections.Generic.List[object]]::new()
$i = 0
foreach ($it in $items) {
  $i++
  $slug = if ($it.slug) { Get-Slug $it.slug } else { Get-Slug $it.name }
  # Variantes y animaciones comparten espacio de ids: prefija las variantes para no chocar.
  $base = if ($it.type -eq 'variant') { "variant-{0}-{1}" -f $it.id, $slug } else { "{0}-{1}" -f $it.id, $slug }
  $dir = Join-Path $root $base
  New-Item -ItemType Directory -Force -Path $dir | Out-Null
  Write-Host ("[{0}/{1}] {2}" -f $i, $items.Count, $it.name)

  $files = @{}
  if (-not $SkipVideos) {
    if (-not $ThumbsOnly -and (Save-Url $it.preview (Join-Path $dir 'preview.mp4'))) { $files.preview = "$base/preview.mp4" }
    if (Save-Url $it.thumbnail (Join-Path $dir 'thumb.mp4')) { $files.thumb = "$base/thumb.mp4" }
  }

  $spec = $null
  if ($it.type -eq 'animation') {
    try {
      $detail = Invoke-RestMethod -Uri "https://api.ccleaf.com/api/v1/animations/$($it.id)" -Headers $hdr
      $a = if ($detail.data) { $detail.data } else { $detail }
      if ($a.template) {
        $fields = Get-EditableFields $a.template
        Write-Utf8NoBom (Join-Path $dir 'template.json') ($a.template | ConvertTo-Json -Depth 40)
        Write-Utf8NoBom (Join-Path $dir 'customizacion.md') (Format-Customization $it $a.template $fields)
        $files.template = "$base/template.json"
        $files.customization = "$base/customizacion.md"
        $spec = @{
          resolution = $a.template.resolution
          frame_rate = $a.template.frame_rate
          length     = $a.template.animation_length
          fields     = @($fields | ForEach-Object { @{ name = $_.name; kind = (Get-KindLabel $_); type = $_.type; default = $_.value } })
        }
      }
    } catch { Write-Warning "  ! spec $($it.id): $($_.Exception.Message)" }
  }
  elseif ($it.type -eq 'variant') {
    # Una variante no tiene template propio: usa el de su animacion base (root_animation_id)
    # y guarda sus valores en field_values, que ya describe por si solo que es customizable.
    try {
      $detail = Invoke-RestMethod -Uri "https://api.ccleaf.com/api/v1/variants/$($it.id)" -Headers $hdr
      $vv = if ($detail.data) { $detail.data } else { $detail }
      $fields = @($vv.field_values | Where-Object { $_.name -and $_.name -notmatch 'Controls' })
      $baseAnim = Get-BaseAnimation $vv.root_animation_id
      $tpl = if ($baseAnim) { $baseAnim.template } else { $null }
      $baseName = if ($baseAnim) { $baseAnim.name } else { "animacion #$($vv.root_animation_id)" }
      Write-Utf8NoBom (Join-Path $dir 'variant.json') ($vv | ConvertTo-Json -Depth 40)
      Write-Utf8NoBom (Join-Path $dir 'customizacion.md') (Format-Customization $it $tpl $fields $baseName)
      $files.variant = "$base/variant.json"
      $files.customization = "$base/customizacion.md"
      $spec = @{
        resolution = if ($tpl) { $tpl.resolution } else { $null }
        frame_rate = if ($tpl) { $tpl.frame_rate } else { $null }
        length     = if ($tpl) { $tpl.animation_length } else { $null }
        variant_of = $vv.root_animation_id
        fields     = @($fields | ForEach-Object { @{ name = $_.name; kind = (Get-KindLabel $_); type = $_.type; default = $_.value } })
      }
    } catch { Write-Warning "  ! variant $($it.id): $($_.Exception.Message)" }
  }

  [void]$manifest.Add([ordered]@{
    id            = $it.id
    name          = $it.name
    slug          = $it.slug
    folder        = $base
    type          = $it.type
    description   = $it.description
    categories    = @($it.categories | ForEach-Object { $_.slug })
    subcategories = @($it.subcategories | ForEach-Object { $_.slug })
    tags          = @($it.tags | ForEach-Object { $_.slug })
    tier          = $it.subscription_tier_id
    spec          = $spec
    files         = $files
  })
}

# 3) Manifest global
$idxPath = Join-Path $root 'index.json'
Write-Utf8NoBom $idxPath (@{ source = 'app.ccleaf.com'; subcategory = $Subcategory; fetched_at = (Get-Date).ToString('o'); count = $manifest.Count; items = $manifest } | ConvertTo-Json -Depth 40)

Write-Host ("Listo: {0} plantillas. Manifest -> {1}" -f $manifest.Count, $idxPath) -ForegroundColor Green
