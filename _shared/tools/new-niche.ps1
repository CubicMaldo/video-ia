[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^[a-z0-9][a-z0-9-]*$')]
    [string]$Name,

    [string]$Niche = 'Pendiente: describe aqui el nicho, la audiencia y la plataforma.'
)

$ErrorActionPreference = 'Stop'
$Shared = Split-Path -Parent $PSScriptRoot
$Suite = Join-Path (Split-Path -Parent $Shared) "$Name-video-suite"
if (Test-Path -LiteralPath $Suite) { throw "Ya existe $Suite" }

Copy-Item -LiteralPath (Join-Path $Shared 'templates\niche') -Destination $Suite -Recurse

$utf8 = New-Object System.Text.UTF8Encoding($false)
$agents = Join-Path $Suite 'AGENTS.md'
$text = [System.IO.File]::ReadAllText($agents, $utf8).Replace('__NICHE_NAME__', "$Name video suite")
[System.IO.File]::WriteAllText($agents, $text, $utf8)
[System.IO.File]::WriteAllText((Join-Path $Suite 'CLAUDE.md'), "@AGENTS.md`n", $utf8)
[System.IO.File]::WriteAllText((Join-Path $Suite 'docs\BRIEF.md'), "# Brief del nicho: $Name`n`n$Niche`n", $utf8)

foreach ($tool in 'qa-export', 'master-audio', 'backup-scene', 'transcribe', 'cut-clips') {
    $body = "try {`n    & (Join-Path `$PSScriptRoot '..\..\_shared\tools\$tool.ps1') @args`n    exit `$LASTEXITCODE`n} catch {`n    Write-Error `$_`n    exit 1`n}`n"
    [System.IO.File]::WriteAllText((Join-Path $Suite "tools\$tool.ps1"), $body, $utf8)
}

$skills = Join-Path $Suite '.agents\skills'
New-Item -ItemType Directory -Force -Path $skills, (Join-Path $Suite '.claude') | Out-Null
$ignore = @(Get-ChildItem -LiteralPath (Join-Path $Shared 'skills') -Directory | ForEach-Object {
    New-Item -ItemType Junction -Path (Join-Path $skills $_.Name) -Target $_.FullName | Out-Null
    ".agents/skills/$($_.Name)/"
})
New-Item -ItemType Junction -Path (Join-Path $Suite '.claude\skills') -Target $skills | Out-Null

$assets = Join-Path $Shared 'assets'
$links = @(Get-ChildItem -LiteralPath (Join-Path $assets 'music') -Directory) +
    @('impacts', 'risers', 'ui', 'whooshes' | ForEach-Object { Get-Item -LiteralPath (Join-Path $assets "sfx\$_") })
foreach ($dir in $links) {
    $parent = Join-Path $Suite "assets\$($dir.Parent.Name)"
    New-Item -ItemType Directory -Force -Path $parent | Out-Null
    New-Item -ItemType Junction -Path (Join-Path $parent $dir.Name) -Target $dir.FullName | Out-Null
}

$gitignore = Join-Path $Suite '.gitignore'
Move-Item -LiteralPath (Join-Path $Suite 'gitignore') -Destination $gitignore
[System.IO.File]::AppendAllText($gitignore, (($ignore -join "`n") + "`n"), $utf8)
if (Get-Command git -ErrorAction SilentlyContinue) { git -C $Suite init --quiet }

Write-Output "Nicho creado: $Suite ($($ignore.Count) skills y $($links.Count) carpetas de audio enlazadas)"
Write-Output 'Abre un agente en esa carpeta y pidele: "Sigue el Primer arranque de AGENTS.md".'
