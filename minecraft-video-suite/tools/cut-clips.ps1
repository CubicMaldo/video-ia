try {
    & (Join-Path $PSScriptRoot '..\..\_shared\tools\cut-clips.ps1') @args
    exit $LASTEXITCODE
} catch {
    Write-Error $_
    exit 1
}
