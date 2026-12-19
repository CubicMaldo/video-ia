try {
    & (Join-Path $PSScriptRoot '..\..\_shared\tools\backup-scene.ps1') @args
    exit $LASTEXITCODE
} catch {
    Write-Error $_
    exit 1
}
