try {
    & (Join-Path $PSScriptRoot '..\..\_shared\tools\master-audio.ps1') @args
    exit $LASTEXITCODE
} catch {
    Write-Error $_
    exit 1
}
