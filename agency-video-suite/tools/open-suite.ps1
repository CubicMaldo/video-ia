try {
    & (Join-Path $PSScriptRoot '..\..\_shared\tools\open-suite.ps1') -SuiteRoot (Split-Path -Parent $PSScriptRoot) -OnlyArtCraft @args
} catch {
    Write-Error $_
    exit 1
}
