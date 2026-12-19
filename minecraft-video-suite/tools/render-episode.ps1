param([string]$Name)
try {
    if ([string]::IsNullOrWhiteSpace($Name)) { throw 'Uso: render-episode.ps1 -Name <episodio> [-Quality draft|standard|high|delivery] [-SkipCues]' }
    $ep = Join-Path (Split-Path -Parent $PSScriptRoot) "episodes\$Name"
    & (Join-Path $PSScriptRoot '..\..\_shared\tools\render-episode.ps1') -EpisodeDir $ep @args
    exit $LASTEXITCODE
} catch {
    Write-Error $_
    exit 1
}
