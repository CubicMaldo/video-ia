try {
    & (Join-Path $PSScriptRoot '..\..\_shared\tools\export-timeline.ps1') @args
    exit $LASTEXITCODE
} catch {
    Write-Error $_
    exit 1
}
