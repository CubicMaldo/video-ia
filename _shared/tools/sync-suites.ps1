<#
.SYNOPSIS
Sincroniza junctions de skills compartidos y valida paridad entre todas las suites (*-video-suite).
.EXAMPLE
powershell -ExecutionPolicy Bypass -File _shared\tools\sync-suites.ps1
powershell -ExecutionPolicy Bypass -File _shared\tools\sync-suites.ps1 -Check
#>
[CmdletBinding()]
param(
    [switch]$Check
)

$ErrorActionPreference = 'Stop'
$SharedRoot = Split-Path -Parent $PSScriptRoot
$RepoRoot = Split-Path -Parent $SharedRoot
$SharedSkills = @(Get-ChildItem -LiteralPath (Join-Path $SharedRoot 'skills') -Directory | Sort-Object Name)
$Suites = @(Get-ChildItem -LiteralPath $RepoRoot -Directory -Filter '*-video-suite' | Sort-Object Name)

if ($Suites.Count -eq 0) {
    throw "No se encontraron carpetas *-video-suite en $RepoRoot"
}

$utf8 = New-Object System.Text.UTF8Encoding($false)
$issues = New-Object System.Collections.Generic.List[string]
$fixed = New-Object System.Collections.Generic.List[string]

foreach ($suite in $Suites) {
    $name = $suite.Name
    $root = $suite.FullName
    $agentsSkills = Join-Path $root '.agents\skills'
    $claudeSkills = Join-Path $root '.claude\skills'

    # 1. Sin repo git anidado dentro del monorepo
    if (Test-Path -LiteralPath (Join-Path $root '.git')) {
        $issues.Add("${name}: tiene un .git anidado dentro del monorepo.")
    }

    # 2. Archivos base requeridos por suite
    foreach ($req in @('AGENTS.md', 'CLAUDE.md', 'suite.json', '.mcp.json', '.agents\hooks.json', 'tools\session-start-hook.ps1')) {
        if (-not (Test-Path -LiteralPath (Join-Path $root $req))) {
            $issues.Add("${name}: falta $req")
        }
    }

    # 3. FigCraft siempre en modo --attach 9879
    foreach ($cfg in @(Get-ChildItem -Path "$root\.mcp.json", "$root\.agents\plugins\*\mcp_config.json" -Force -ErrorAction SilentlyContinue)) {
        try {
            $fc = (Get-Content -LiteralPath $cfg.FullName -Raw -Encoding UTF8 | ConvertFrom-Json).mcpServers.figcraft
            if ($fc -and $fc.args -notcontains '--attach') {
                $issues.Add("${name}: $($cfg.Name) debe usar figcraft 'mcp --attach 9879'")
            }
        } catch {
            $issues.Add("${name}: JSON invalido en $($cfg.FullName)")
        }
    }

    # 4. Junctions de skills compartidos en .agents/skills/
    if (-not (Test-Path -LiteralPath $agentsSkills)) {
        if ($Check) { $issues.Add("${name}: falta .agents/skills") }
        else { New-Item -ItemType Directory -Force -Path $agentsSkills | Out-Null }
    }

    $gitignorePath = Join-Path $root '.gitignore'
    $gitignoreLines = New-Object System.Collections.Generic.List[string]
    if (Test-Path -LiteralPath $gitignorePath) {
        foreach ($line in @(Get-Content -LiteralPath $gitignorePath -Encoding UTF8)) {
            $gitignoreLines.Add([string]$line)
        }
    }
    $gitignoreDirty = $false

    foreach ($sk in $SharedSkills) {
        $link = Join-Path $agentsSkills $sk.Name
        if (-not (Test-Path -LiteralPath $link)) {
            if ($Check) {
                $issues.Add("${name}: falta junction de skill compartido '$($sk.Name)' en .agents/skills/")
            } else {
                New-Item -ItemType Junction -Path $link -Target $sk.FullName | Out-Null
                $fixed.Add("${name}: creada junction .agents/skills/$($sk.Name)")
            }
        }
        $ignoreEntry = ".agents/skills/$($sk.Name)/"
        if ($gitignoreLines -notcontains $ignoreEntry) {
            if ($Check) {
                $issues.Add("${name}: falta '$ignoreEntry' en .gitignore")
            } else {
                $gitignoreLines.Add($ignoreEntry)
                $gitignoreDirty = $true
                $fixed.Add("${name}: agregado '$ignoreEntry' a .gitignore")
            }
        }
    }

    if ($gitignoreDirty) {
        [System.IO.File]::WriteAllText($gitignorePath, (($gitignoreLines -join "`n") + "`n"), $utf8)
    }

    # 5. Paridad .claude/skills -> .agents/skills (junction o espejo completo)
    if (-not (Test-Path -LiteralPath $claudeSkills)) {
        if ($Check) {
            $issues.Add("${name}: falta .claude/skills")
        } else {
            New-Item -ItemType Directory -Force -Path (Join-Path $root '.claude') | Out-Null
            New-Item -ItemType Junction -Path $claudeSkills -Target $agentsSkills | Out-Null
            $fixed.Add("${name}: creada junction .claude/skills -> .agents/skills")
        }
    } else {
        $csItem = Get-Item -LiteralPath $claudeSkills -Force
        if (-not $csItem.LinkType) {
            foreach ($sk in $SharedSkills) {
                $cLink = Join-Path $claudeSkills $sk.Name
                if (-not (Test-Path -LiteralPath $cLink)) {
                    if ($Check) {
                        $issues.Add("${name}: falta junction '$($sk.Name)' en .claude/skills/")
                    } else {
                        New-Item -ItemType Junction -Path $cLink -Target $sk.FullName | Out-Null
                        $fixed.Add("${name}: creada junction .claude/skills/$($sk.Name)")
                    }
                }
            }
        }
    }
}

# 6. .claude/settings.json de la raiz y de cada suite: copia exacta de _shared/claude-settings.json
$settings = [System.IO.File]::ReadAllText((Join-Path $SharedRoot 'claude-settings.json'), $utf8).Replace('__SHARED__', $SharedRoot.Replace('\', '/'))
foreach ($dir in @($RepoRoot) + @($Suites | ForEach-Object { $_.FullName })) {
    $target = Join-Path $dir '.claude\settings.json'
    $current = if (Test-Path -LiteralPath $target) { [System.IO.File]::ReadAllText($target, $utf8) } else { '' }
    if ($current -ceq $settings) { continue }
    if ($Check) {
        $issues.Add("$(Split-Path -Leaf $dir): .claude/settings.json no coincide con _shared/claude-settings.json")
    } else {
        New-Item -ItemType Directory -Force -Path (Join-Path $dir '.claude') | Out-Null
        [System.IO.File]::WriteAllText($target, $settings, $utf8)
        $fixed.Add("$(Split-Path -Leaf $dir): escrito .claude/settings.json")
    }
}

foreach ($f in $fixed) { Write-Output "FIXED: $f" }
foreach ($i in $issues) { Write-Output "ISSUE: $i" }

if ($issues.Count -gt 0) {
    Write-Output "sync-suites: $($issues.Count) problema(s) encontrado(s)."
    exit 1
}
Write-Output "sync-suites: OK ($($Suites.Count) suites verificadas, $($SharedSkills.Count) skills compartidos, $($fixed.Count) arreglo(s))."
exit 0
