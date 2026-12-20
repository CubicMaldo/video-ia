<#
.SYNOPSIS
Renderiza un .blend en una GPU de Google Colab (unidades de la suscripcion) via google-colab-cli en WSL.
.EXAMPLE
tools\colab-render.ps1 -Blend episodes\test-02-mc\blender\test-02-mc.blend -Start 1 -End 1
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$Blend,
    [int]$Start,
    [int]$End,
    [ValidateSet('T4', 'L4', 'G4', 'A100', 'H100')][string]$Gpu = 'T4',
    [ValidateSet('', 'CYCLES', 'BLENDER_EEVEE_NEXT')][string]$Engine = '',
    [int]$Chunk = 50,
    [string]$OutDir,
    [string]$Blender = "$env:LOCALAPPDATA\Programs\Blender Foundation\blender-4.5.18-windows-x64\blender.exe"
)

$ErrorActionPreference = 'Stop'
$Blend = (Resolve-Path -LiteralPath $Blend).Path
if (-not $OutDir) { $OutDir = Join-Path (Split-Path -Parent $Blend) 'render_colab' }
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$work = Join-Path $env:TEMP "colab-render-$PID"
New-Item -ItemType Directory -Force -Path $work | Out-Null
$session = $null

# El limite de tiempo existe porque la CLI se queda colgada si pierde la conexion (maquina encendida).
$limit = 600 + 6 * $Chunk
function Invoke-Colab {
    & wsl.exe --cd $work -e bash -lc 'exec timeout "$0" colab "$@"' $limit @args
    if ($LASTEXITCODE -ne 0) { throw "colab $($args[0]) fallo (exit $LASTEXITCODE)" }
}

function Stop-Colab {
    & wsl.exe -e bash -lc 'timeout 120 colab stop -s "$1"' colab $session
    if ($LASTEXITCODE -ne 0) { Write-Warning "No se pudo cerrar $session; revisa 'colab sessions' para no gastar unidades." }
}

$created = $false
try {
    Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'colab_render.py') -Destination $work
    $packed = (Join-Path $work 'scene.blend') -replace '\\', '/'
    $py = "import bpy;bpy.ops.file.pack_all();" +
        "m=[i.filepath for i in bpy.data.images if i.source=='FILE' and not i.packed_file];" +
        "assert not m and not bpy.data.libraries, f'sin empaquetar: {m} {list(bpy.data.libraries)}';" +
        "s=bpy.context.scene;print('RANGE',s.frame_start,s.frame_end);" +
        "bpy.ops.wm.save_as_mainfile(filepath='$packed',copy=True)"
    $log = & $Blender -b $Blend --python-exit-code 1 --python-expr $py
    if ($LASTEXITCODE -ne 0) { $log | Write-Output; throw 'No se pudo empaquetar la escena.' }
    $range = ($log | Select-String '^RANGE (\d+) (\d+)').Matches[0].Groups
    if (-not $PSBoundParameters.ContainsKey('Start')) { $Start = [int]$range[1].Value }
    if (-not $PSBoundParameters.ContainsKey('End')) { $End = [int]$range[2].Value }

    for ($a = $Start; $a -le $End; $a += $Chunk) {
        $b = [math]::Min($a + $Chunk - 1, $End)
        $missing = $a..$b | Where-Object { -not (Test-Path -LiteralPath (Join-Path $OutDir ('f_{0:0000}.png' -f $_))) }
        if (-not $missing) { continue }
        Write-Output "== frames $a-$b"
        for ($try = 1; ; $try++) {
            try {
                if (-not $created) {
                    $session = "render-$PID-$a-$try"
                    $created = $true
                    Invoke-Colab new -s $session --gpu $Gpu
                    Invoke-Colab upload -s $session scene.blend /content/scene.blend
                }
                # Un corte puede llegar con el bloque ya renderizado: la descarga decide si sirvio.
                try {
                    Invoke-Colab exec -s $session -f colab_render.py --timeout 0 --env "START=$a" --env "END=$b" --env "ENGINE=$Engine"
                } catch { Write-Warning "$_" }
                Invoke-Colab download -s $session "/content/chunk_$a.zip" "chunk_$a.zip"
                Expand-Archive -LiteralPath (Join-Path $work "chunk_$a.zip") -DestinationPath $OutDir -Force
                Remove-Item -LiteralPath (Join-Path $work "chunk_$a.zip")
                break
            } catch {
                if ($try -ge 3) { throw }
                Write-Warning "$_. Reintento $try con una maquina nueva."
                Stop-Colab
                $created = $false
            }
        }
    }
    Write-Output "Listo -> $OutDir"
} finally {
    if ($created) { Stop-Colab }
    Remove-Item -LiteralPath $work -Recurse -Force
}
