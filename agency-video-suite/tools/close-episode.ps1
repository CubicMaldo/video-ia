try {
    & (Join-Path $PSScriptRoot '..\..\_shared\tools\close-episode.ps1') @args
    exit $LASTEXITCODE
} catch {
    Write-Error $_
    exit 1
}
