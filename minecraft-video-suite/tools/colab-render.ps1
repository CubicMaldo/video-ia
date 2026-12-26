try {
    & (Join-Path $PSScriptRoot '..\..\_shared\tools\colab-render.ps1') @args
    exit $LASTEXITCODE
} catch {
    Write-Error $_
    exit 1
}
