[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$SuiteRoot = Split-Path -Parent $PSScriptRoot

$Results = New-Object System.Collections.Generic.List[object]

function Add-Check {
    param(
        [string]$Category,
        [string]$Name,
        [bool]$Ok,
        [string]$Detail,
        [bool]$Required = $true
    )
    $status = if ($Ok) { 'OK' } elseif ($Required) { 'MISSING' } else { 'PENDING' }
    $Results.Add([pscustomobject]@{
        Category = $Category
        Name     = $Name
        Status   = $status
        Detail   = $Detail
    }) | Out-Null
}

function Test-CliCommand {
    param([string]$Cmd)
    $found = Get-Command $Cmd -ErrorAction SilentlyContinue
    if ($found) { return @{ Ok = $true; Detail = $found.Source } }
    return @{ Ok = $false; Detail = 'No encontrado en PATH' }
}

# 1. Core CLI binaries
foreach ($cmd in @('ffmpeg', 'ffprobe', 'uv', 'uvx', 'node', 'git')) {
    $res = Test-CliCommand -Cmd $cmd
    Add-Check -Category 'CLI' -Name $cmd -Ok $res.Ok -Detail $res.Detail
}

# 2. ArtCraft native MCP CLIs
$artcraftBins = @(
    @{ Name = 'EffectCraft CLI'; Path = 'C:\Program Files\ArtCraft\EffectCraft\effectcraft-cli.exe' },
    @{ Name = 'FigCraft CLI';    Path = 'C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe' },
    @{ Name = 'FilmCraft CLI';   Path = 'C:\Program Files\ArtCraft\FilmCraft\filmcraft-cli.exe' }
)
foreach ($bin in $artcraftBins) {
    $ok = Test-Path -LiteralPath $bin.Path
    Add-Check -Category 'ArtCraft' -Name $bin.Name -Ok $ok -Detail $bin.Path
}

# 3. Blender & MCP addon
$blenderRoots = @(
    "$env:LOCALAPPDATA\Programs\Blender Foundation",
    'C:\Program Files\Blender Foundation'
)
$blenderExe = $null
foreach ($root in $blenderRoots) {
    if (Test-Path -LiteralPath $root) {
        $match = Get-ChildItem -LiteralPath $root -Recurse -Filter 'blender.exe' -ErrorAction SilentlyContinue |
            Sort-Object FullName -Descending | Select-Object -First 1
        if ($match) { $blenderExe = $match.FullName; break }
    }
}
if (-not $blenderExe) {
    $bCmd = Get-Command blender -ErrorAction SilentlyContinue
    if ($bCmd) { $blenderExe = $bCmd.Source }
}
Add-Check -Category '3D' -Name 'Blender' -Ok ($null -ne $blenderExe) -Detail $(if ($blenderExe) { $blenderExe } else { 'No encontrado' })

$blenderConfig = Join-Path $env:APPDATA 'Blender Foundation\Blender'
$mcpAddon = $null
$mcprep = $null
if (Test-Path -LiteralPath $blenderConfig) {
    $mcpAddon = Get-ChildItem -LiteralPath $blenderConfig -Recurse -Filter 'blender_mcp.py' -ErrorAction SilentlyContinue |
        Select-Object -First 1
    $mcprep = Get-ChildItem -LiteralPath $blenderConfig -Recurse -Directory -Filter '*mcprep*' -ErrorAction SilentlyContinue |
        Select-Object -First 1
}
Add-Check -Category '3D' -Name 'Addon blender_mcp.py' -Ok ($null -ne $mcpAddon) -Detail $(if ($mcpAddon) { $mcpAddon.FullName } else { 'Instalar addon MCP for Blender' })
Add-Check -Category 'Minecraft' -Name 'Addon MCPrep' -Ok ($null -ne $mcprep) -Detail $(if ($mcprep) { $mcprep.FullName } else { 'Pendiente de instalar manualmente' }) -Required $false

# Mineways check (PATH + common folders)
$mineways = (Get-Command mineways -ErrorAction SilentlyContinue).Source
if (-not $mineways) {
    foreach ($dir in @('C:\Program Files', 'C:\Tools', "$env:USERPROFILE\Downloads", "$env:USERPROFILE\Documents")) {
        if (Test-Path -LiteralPath $dir) {
            $mw = Get-ChildItem -LiteralPath $dir -Depth 2 -Filter '*mineways*.exe' -ErrorAction SilentlyContinue |
                Select-Object -First 1
            if ($mw) { $mineways = $mw.FullName; break }
        }
    }
}
Add-Check -Category 'Minecraft' -Name 'Mineways' -Ok ($null -ne $mineways) -Detail $(if ($mineways) { $mineways } else { 'Pendiente de instalar manualmente' }) -Required $false

# 4. Suite content & configs
$mcpFile = Join-Path $SuiteRoot '.mcp.json'
Add-Check -Category 'Suite' -Name '.mcp.json (Claude Code)' -Ok (Test-Path -LiteralPath $mcpFile) -Detail $mcpFile

$agPluginManifest = Join-Path $SuiteRoot '.agents\plugins\minecraft-video-mcp\plugin.json'
$agPluginMcp = Join-Path $SuiteRoot '.agents\plugins\minecraft-video-mcp\mcp_config.json'
$agPluginOk = (Test-Path -LiteralPath $agPluginManifest) -and (Test-Path -LiteralPath $agPluginMcp)
Add-Check -Category 'Suite' -Name 'Plugin Antigravity (local)' -Ok $agPluginOk -Detail (Join-Path $SuiteRoot '.agents\plugins\minecraft-video-mcp')

$refsDir = Join-Path $SuiteRoot 'references'
$refCount = @(Get-ChildItem -LiteralPath $refsDir -File -ErrorAction SilentlyContinue |
    Where-Object { $_.Extension -in @('.png', '.jpg', '.jpeg', '.webp', '.mp4') }).Count
Add-Check -Category 'Suite' -Name 'Referencias SpeedSilver' -Ok ($refCount -ge 2) -Detail "$refCount archivo(s) visual(es) en references/ (min. recomendado: 2)" -Required $false

foreach ($sub in @('worlds', 'rigs', 'hud-templates', 'sfx', 'music', 'fonts')) {
    $p = Join-Path $SuiteRoot "assets\$sub"
    $count = @(Get-ChildItem -LiteralPath $p -File -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -ne '.gitkeep' -and $_.Name -ne 'README.md' }).Count
    foreach ($child in @(Get-ChildItem -LiteralPath $p -Directory -ErrorAction SilentlyContinue)) {
        $count += @(Get-ChildItem -LiteralPath $child.FullName -File -ErrorAction SilentlyContinue |
            Where-Object { $_.Name -ne '.gitkeep' -and $_.Name -ne 'README.md' }).Count
    }
    Add-Check -Category 'Assets' -Name "assets/$sub" -Ok ($count -gt 0) -Detail "$count archivo(s)" -Required $false
}

$saPy = 'C:\Users\Maldonado\Documents\Projects\video-ia\studio-motor-video\workers\audio\.venv\Scripts\python.exe'
Add-Check -Category 'Audio' -Name 'studio-audio (.venv)' -Ok (Test-Path -LiteralPath $saPy) -Detail $saPy -Required $false

# 5. Bridges en vivo
$token = [Environment]::GetEnvironmentVariable('FILMCRAFT_CONTROL_TOKEN', 'User')
Add-Check -Category 'Bridge' -Name 'FILMCRAFT_CONTROL_TOKEN (User)' -Ok ($token -match '^[0-9a-fA-F]{64}$') -Detail 'Sin token valido FilmCraft desactiva el control server 9878'

$bridgePorts = @(
    @{ Name = 'Blender MCP 9876';     Port = 9876; Fix = 'Blender: N > MCP for Blender > Connect to MCP server' },
    @{ Name = 'EffectCraft 9877';     Port = 9877; Fix = 'tools\open-suite.ps1 -Only EffectCraft' },
    @{ Name = 'FilmCraft 9878';       Port = 9878; Fix = 'tools\open-suite.ps1 -Only FilmCraft' }
)
foreach ($b in $bridgePorts) {
    $client = New-Object Net.Sockets.TcpClient
    $open = $client.ConnectAsync('127.0.0.1', $b.Port).Wait(500) -and $client.Connected
    $client.Dispose()
    Add-Check -Category 'Bridge' -Name $b.Name -Ok $open -Detail $(if ($open) { 'Escuchando' } else { $b.Fix }) -Required $false
}

$figState = Join-Path $env:APPDATA 'FigCraft\state.json'
$figAgents = if (Test-Path -LiteralPath $figState) { (Get-Content -Raw -LiteralPath $figState | ConvertFrom-Json).prefs.agents } else { $null }
$figOk = $figAgents -and $figAgents.allowAgentControl -and $figAgents.readRoot -eq $SuiteRoot -and $figAgents.writeRoot -eq $SuiteRoot
Add-Check -Category 'Bridge' -Name 'FigCraft agent roots' -Ok ([bool]$figOk) -Detail "state.json prefs.agents readRoot/writeRoot deben ser $SuiteRoot (si no, el MCP cae en headless o rechaza la ventana)" -Required $false

$Results | Format-Table -AutoSize

$missingReq = @($Results | Where-Object { $_.Status -eq 'MISSING' })
if ($missingReq.Count -gt 0) {
    Write-Output "FALTAN $($missingReq.Count) herramienta(s) requerida(s)."
    exit 1
}
Write-Output "Entorno base OK. Revisa los elementos PENDING antes de producir el episodio piloto."
exit 0
