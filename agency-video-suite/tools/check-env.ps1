[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$SuiteRoot = Split-Path -Parent $PSScriptRoot
$SharedRoot = Join-Path (Split-Path -Parent $SuiteRoot) '_shared'
. (Join-Path $SharedRoot 'tools\paths.ps1')
$Results = New-Object System.Collections.Generic.List[object]

function Add-Check {
    param([string]$Category, [string]$Name, [bool]$Ok, [string]$Detail, [bool]$Required = $true)
    $status = if ($Ok) { 'OK' } elseif ($Required) { 'MISSING' } else { 'PENDING' }
    $Results.Add([pscustomobject]@{ Category = $Category; Name = $Name; Status = $status; Detail = $Detail }) | Out-Null
}

foreach ($cmd in @('ffmpeg', 'ffprobe', 'git', 'node')) {
    $f = Get-Command $cmd -ErrorAction SilentlyContinue
    Add-Check -Category 'CLI' -Name $cmd -Ok ($null -ne $f) -Detail $(if ($f) { $f.Source } else { 'No encontrado' })
}

$nodeCmd = Get-Command node -ErrorAction SilentlyContinue
if ($nodeCmd) {
    $nodeVer = (& node --version).TrimStart('v')
    Add-Check -Category 'CLI' -Name 'node >= 22.19 (HyperFrames)' -Ok ([version]$nodeVer -ge [version]'22.19.0') -Detail "v$nodeVer"
}
$earshot = Get-Command earshot -ErrorAction SilentlyContinue
Add-Check -Category 'CLI' -Name 'earshot (SFX generados)' -Ok ($null -ne $earshot) -Detail $(if ($earshot) { $earshot.Source } else { 'Opcional: uv tool install earshot' }) -Required $false

$hfCli = Join-Path $SharedRoot 'skills\hyperframes\scripts\plugin-cli.mjs'
Add-Check -Category 'Pipeline' -Name 'HyperFrames CLI (skill)' -Ok (Test-Path -LiteralPath $hfCli) -Detail $hfCli
foreach ($t in @('render-episode.ps1', 'master-audio.ps1', 'qa-export.ps1', 'sfx-cues.mjs', 'sfx-catalog.mjs', 'hf-check.mjs')) {
    $p = Join-Path $SharedRoot "tools\$t"
    Add-Check -Category 'Pipeline' -Name $t -Ok (Test-Path -LiteralPath $p) -Detail $p
}
$catalog = Join-Path $SharedRoot 'assets\sfx\catalog.json'
Add-Check -Category 'Pipeline' -Name 'Catalogo SFX' -Ok (Test-Path -LiteralPath $catalog) -Detail $(if (Test-Path -LiteralPath $catalog) { $catalog } else { "Falta: node $SharedRoot\tools\sfx-catalog.mjs" })
$kit = Join-Path $SuiteRoot 'assets\hud-templates\agency-kit\assets'
Add-Check -Category 'Pipeline' -Name 'agency-kit (kit + motion-kit + fuentes)' -Ok ((Test-Path -LiteralPath (Join-Path $kit 'kit.css')) -and (Test-Path -LiteralPath (Join-Path $kit 'kit.js')) -and (Test-Path -LiteralPath (Join-Path $kit 'motion-kit.css')) -and (Test-Path -LiteralPath (Join-Path $kit 'motion-kit.js')) -and @(Get-ChildItem -LiteralPath (Join-Path $kit 'fonts') -File -ErrorAction SilentlyContinue | Where-Object { $_.Extension -in @('.ttf', '.woff2', '.otf') }).Count -ge 2) -Detail $kit
Add-Check -Category 'Pipeline' -Name 'Plantilla motion' -Ok (Test-Path -LiteralPath (Join-Path $SuiteRoot 'episodes\_template\motion\index.html')) -Detail 'episodes\_template\motion'

foreach ($bin in @(
    @{ Name = 'EffectCraft CLI'; Path = (Resolve-ArtCraftExe -App EffectCraft -Cli) },
    @{ Name = 'FigCraft CLI';    Path = (Resolve-ArtCraftExe -App FigCraft -Cli) },
    @{ Name = 'FilmCraft CLI';   Path = (Resolve-ArtCraftExe -App FilmCraft -Cli) }
)) {
    Add-Check -Category 'ArtCraft (MCP / CLI)' -Name $bin.Name -Ok (Test-Path -LiteralPath $bin.Path) -Detail $bin.Path -Required $false
}

Add-Check -Category 'Shared' -Name '_shared/skills' -Ok (Test-Path -LiteralPath (Join-Path $SharedRoot 'skills')) -Detail (Join-Path $SharedRoot 'skills')
Add-Check -Category 'Shared' -Name '_shared/tools' -Ok (Test-Path -LiteralPath (Join-Path $SharedRoot 'tools')) -Detail (Join-Path $SharedRoot 'tools')
Add-Check -Category 'Suite' -Name 'suite.json' -Ok (Test-Path -LiteralPath (Join-Path $SuiteRoot 'suite.json')) -Detail (Join-Path $SuiteRoot 'suite.json')
Add-Check -Category 'Suite' -Name 'AGENTS.md + CLAUDE.md' -Ok ((Test-Path -LiteralPath (Join-Path $SuiteRoot 'AGENTS.md')) -and (Test-Path -LiteralPath (Join-Path $SuiteRoot 'CLAUDE.md'))) -Detail 'Paridad Claude Code / Antigravity'
Add-Check -Category 'Suite' -Name '.mcp.json (Claude Code)' -Ok (Test-Path -LiteralPath (Join-Path $SuiteRoot '.mcp.json')) -Detail (Join-Path $SuiteRoot '.mcp.json')
Add-Check -Category 'Suite' -Name 'Plugin Antigravity (local)' -Ok ((Test-Path -LiteralPath (Join-Path $SuiteRoot '.agents\plugins\agency-video-mcp\plugin.json')) -and (Test-Path -LiteralPath (Join-Path $SuiteRoot '.agents\plugins\agency-video-mcp\mcp_config.json'))) -Detail (Join-Path $SuiteRoot '.agents\plugins\agency-video-mcp')

$saPy = Join-Path $PSScriptRoot '..\..\..\_archivo\studio-motor-video\workers\audio\.venv\Scripts\python.exe'
Add-Check -Category 'Audio' -Name 'studio-audio (.venv)' -Ok (Test-Path -LiteralPath $saPy) -Detail $saPy -Required $false

$refsCount = @(Get-ChildItem -LiteralPath (Join-Path $SuiteRoot 'references') -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Extension -in @('.png', '.jpg', '.jpeg', '.webp', '.mp4') }).Count
Add-Check -Category 'Suite' -Name 'Referencias de marca' -Ok ($refsCount -ge 2) -Detail "$refsCount archivo(s) visual(es) en references/" -Required $false

foreach ($sub in @('demos', 'hud-templates', 'sfx', 'music', 'fonts', 'brand')) {
    $p = Join-Path $SuiteRoot "assets\$sub"
    $c = @(Get-ChildItem -LiteralPath $p -File -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -ne '.gitkeep' -and $_.Name -ne 'README.md' }).Count
    foreach ($child in @(Get-ChildItem -LiteralPath $p -Directory -ErrorAction SilentlyContinue)) {
        $c += @(Get-ChildItem -LiteralPath $child.FullName -File -ErrorAction SilentlyContinue |
            Where-Object { $_.Name -ne '.gitkeep' -and $_.Name -ne 'README.md' }).Count
    }
    Add-Check -Category 'Assets' -Name "assets/$sub" -Ok ($c -gt 0) -Detail "$c archivo(s)" -Required $false
}

$Results | Format-Table -AutoSize
$missingReq = @($Results | Where-Object { $_.Status -eq 'MISSING' })
if ($missingReq.Count -gt 0) {
    Write-Output "FALTAN $($missingReq.Count) herramienta(s) requerida(s)."
    exit 1
}
Write-Output 'Entorno OK para HyperFrames + EffectCraft/FilmCraft/FigCraft. PENDING = opcional.'
exit 0
