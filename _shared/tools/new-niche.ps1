[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^[a-z0-9][a-z0-9-]*$')]
    [string]$Name,

    [string]$Niche = 'Pendiente: describe aqui el nicho, la audiencia y la plataforma.'
)

$ErrorActionPreference = 'Stop'
$Shared = Split-Path -Parent $PSScriptRoot
$RepoRoot = Split-Path -Parent $Shared
$Suite = Join-Path $RepoRoot "$Name-video-suite"
if (Test-Path -LiteralPath $Suite) { throw "Ya existe $Suite" }

Copy-Item -LiteralPath (Join-Path $Shared 'templates\niche') -Destination $Suite -Recurse

$utf8 = New-Object System.Text.UTF8Encoding($false)
$agents = Join-Path $Suite 'AGENTS.md'
$text = [System.IO.File]::ReadAllText($agents, $utf8).Replace('__NICHE_NAME__', "$Name video suite")
[System.IO.File]::WriteAllText($agents, $text, $utf8)

$suiteJson = Join-Path $Suite 'suite.json'
if (Test-Path -LiteralPath $suiteJson) {
    $sj = [System.IO.File]::ReadAllText($suiteJson, $utf8).Replace('__NICHE_NAME__', "$Name-video-suite")
    [System.IO.File]::WriteAllText($suiteJson, $sj, $utf8)
}

[System.IO.File]::WriteAllText((Join-Path $Suite 'CLAUDE.md'), "@AGENTS.md`n", $utf8)
[System.IO.File]::WriteAllText((Join-Path $Suite 'docs\BRIEF.md'), "# Brief del nicho: $Name`n`n$Niche`n", $utf8)

foreach ($tool in 'qa-export', 'master-audio', 'export-timeline', 'backup-scene', 'transcribe', 'cut-clips', 'close-episode') {
    $body = "try {`n    & (Join-Path `$PSScriptRoot '..\..\_shared\tools\$tool.ps1') @args`n    exit `$LASTEXITCODE`n} catch {`n    Write-Error `$_`n    exit 1`n}`n"
    [System.IO.File]::WriteAllText((Join-Path $Suite "tools\$tool.ps1"), $body, $utf8)
}

$opener = "try {`n    & (Join-Path `$PSScriptRoot '..\..\_shared\tools\open-suite.ps1') -SuiteRoot (Split-Path -Parent `$PSScriptRoot) -OnlyArtCraft @args`n} catch {`n    Write-Error `$_`n    exit 1`n}`n"
[System.IO.File]::WriteAllText((Join-Path $Suite 'tools\open-suite.ps1'), $opener, $utf8)

# Hook de sesion y plugin MCP local de Antigravity (paridad con Claude Code)
$hooksDir = Join-Path $Suite '.agents'
$pluginDir = Join-Path $Suite ".agents\plugins\$Name-video-mcp"
New-Item -ItemType Directory -Force -Path $hooksDir, $pluginDir | Out-Null

$hooksJson = @'
{
  "suite-session-check": {
    "SessionStart": [
      {
        "type": "command",
        "command": "powershell -NoProfile -ExecutionPolicy Bypass -File ..\\tools\\session-start-hook.ps1",
        "timeout": 10
      }
    ]
  }
}
'@
[System.IO.File]::WriteAllText((Join-Path $hooksDir 'hooks.json'), "$hooksJson`n", $utf8)
[System.IO.File]::WriteAllText((Join-Path $pluginDir 'plugin.json'), "{`n  `"name`": `"$Name-video-mcp`"`n}`n", $utf8)
Copy-Item -LiteralPath (Join-Path $Suite '.mcp.json') -Destination (Join-Path $pluginDir 'mcp_config.json') -Force

$hookScript = @"
`$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
try { [void][Console]::In.ReadToEnd() } catch {}

`$SuiteRoot = Split-Path -Parent `$PSScriptRoot
`$refsDir = Join-Path `$SuiteRoot 'references'
`$refCount = @(Get-ChildItem -LiteralPath `$refsDir -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object { `$_.Extension -in @('.png', '.jpg', '.jpeg', '.webp', '.mp4') }).Count

`$msg = "$Name-video-suite activa (paridad Claude Code / Antigravity). Lee AGENTS.md, ../_shared/WORKFLOW.md (y solo el modulo de tu bloque en ../_shared/workflow/), docs/WORKFLOW.md, docs/PIEZAS.md y ../_shared/IMPECCABLE-VIDEO-FLOOR.md."
if (`$refCount -lt 2) {
    `$msg += " Pendiente: references/ tiene `$refCount archivo(s) visual(es); reune >= 3 referencias reales antes de fijar estilo."
} else {
    `$msg += " Referencias visuales detectadas en references/: `$refCount archivo(s)."
}

`$payload = @{ injectSteps = @(@{ systemMessage = @{ systemMessage = `$msg } }) }
Write-Output (`$payload | ConvertTo-Json -Compress -Depth 6)
"@
[System.IO.File]::WriteAllText((Join-Path $Suite 'tools\session-start-hook.ps1'), "$hookScript`n", $utf8)

$skills = Join-Path $Suite '.agents\skills'
New-Item -ItemType Directory -Force -Path $skills, (Join-Path $Suite '.claude') | Out-Null
$ignore = @(Get-ChildItem -LiteralPath (Join-Path $Shared 'skills') -Directory | ForEach-Object {
    New-Item -ItemType Junction -Path (Join-Path $skills $_.Name) -Target $_.FullName | Out-Null
    ".agents/skills/$($_.Name)/"
})
New-Item -ItemType Junction -Path (Join-Path $Suite '.claude\skills') -Target $skills | Out-Null

$assets = Join-Path $Shared 'assets'
$links = @(Get-ChildItem -LiteralPath (Join-Path $assets 'music') -Directory) +
    @('foley', 'impacts', 'memes', 'risers', 'ui', 'whooshes' | ForEach-Object { Get-Item -LiteralPath (Join-Path $assets "sfx\$_") })
foreach ($dir in $links) {
    $parent = Join-Path $Suite "assets\$($dir.Parent.Name)"
    New-Item -ItemType Directory -Force -Path $parent | Out-Null
    New-Item -ItemType Junction -Path (Join-Path $parent $dir.Name) -Target $dir.FullName | Out-Null
}

$gitignore = Join-Path $Suite '.gitignore'
Move-Item -LiteralPath (Join-Path $Suite 'gitignore') -Destination $gitignore
[System.IO.File]::AppendAllText($gitignore, (($ignore -join "`n") + "`n"), $utf8)

# Solo inicializar git si no estamos ya dentro de un monorepo git
if (-not (Test-Path -LiteralPath (Join-Path $RepoRoot '.git')) -and (Get-Command git -ErrorAction SilentlyContinue)) {
    git -C $Suite init --quiet
}

& (Join-Path $PSScriptRoot 'sync-suites.ps1') | Out-Null

Write-Output "Nicho creado: $Suite ($($ignore.Count) skills y $($links.Count) carpetas de audio enlazadas)"
Write-Output 'Abre un agente en esa carpeta y pidele: "Sigue el Primer arranque de AGENTS.md".'
