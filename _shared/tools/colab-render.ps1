<#
.SYNOPSIS
Renderiza un .blend en una GPU de Google Colab (unidades de la suscripcion) via google-colab-cli en WSL.
.DESCRIPTION
Blender trabaja en la maquina en segundo plano y aqui se van descargando los cuadros terminados: la GPU no espera a las descargas y un corte de conexion no para el render.
Solo se piden los cuadros que faltan en -OutDir.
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
    [int]$Blenders = 2,
    [string]$OutDir,
    [switch]$SkipCheck,
    [string]$Blender = ''
)

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'paths.ps1')
if ([string]::IsNullOrWhiteSpace($Blender)) { $Blender = Resolve-BlenderExe -Required }
# Windows suspende el PC a los 10 minutos sin teclado ni raton, y la maquina de Colab seguiria encendida sin que nadie la cierre.
(Add-Type -Name Despierto -Namespace Video -PassThru -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);')::SetThreadExecutionState([uint32]2147483649) | Out-Null
$Blend = (Resolve-Path -LiteralPath $Blend).Path
if (-not $OutDir) { $OutDir = Join-Path (Split-Path -Parent $Blend) 'render_colab' }
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$work = Join-Path $env:TEMP "colab-render-$PID"
New-Item -ItemType Directory -Force -Path $work | Out-Null
$session = $null

# El limite de tiempo existe porque la CLI se queda colgada si pierde la conexion (maquina encendida).
function Invoke-Colab([int]$Limit) {
    & wsl.exe --cd $work -e bash -lc 'exec timeout "$0" colab "$@"' $Limit @args
    if ($LASTEXITCODE -ne 0) { throw "colab $($args[0]) fallo (exit $LASTEXITCODE)" }
}

# Repetir una subida o una orden es seguro: se insiste en la misma maquina, que ya esta pagada.
function Invoke-Terco([scriptblock]$Hacer) {
    for ($i = 1; ; $i++) {
        try { return & $Hacer } catch {
            if ($i -ge 4 -or -not (Test-Colab)) { throw }
            Write-Warning "$_. Se repite en la misma maquina."
            Start-Sleep -Seconds (5 * $i)
        }
    }
}

# Google rechaza maquinas por falta de sitio o porque ya hay otra abierta: se espera turno hasta una hora.
function New-Colab {
    for ($i = 1; ; $i++) {
        try { return Invoke-Colab 300 new -s $session --gpu $Gpu } catch {
            if ($i -ge 30) { throw }
            Write-Warning "Colab no da una $Gpu ahora mismo; otro intento en 2 min ($i de 30)."
            if (Test-Colab) { Stop-Colab }
            Start-Sleep -Seconds 120
        }
    }
}

function Send-Orden([string]$Orden) {
    $vars = @("ORDEN=$Orden") + $args | ForEach-Object { '--env', $_ }
    Invoke-Colab 120 exec -s $session -f colab_render.py --timeout 100 @vars
}

# Falso solo si el servidor contesta y la maquina ya no esta en su lista.
function Test-Colab {
    $vivas = & wsl.exe -e bash -lc 'timeout 60 colab sessions'
    $LASTEXITCODE -ne 0 -or "$vivas".Contains("[$session]")
}

function Stop-Colab {
    & wsl.exe -e bash -lc 'timeout 120 colab stop -s "$1"' colab $session | Write-Host
    if ($LASTEXITCODE -ne 0) { Write-Warning "No se pudo cerrar $session; revisa 'colab sessions' para no gastar unidades." }
}

function Get-Missing {
    $Start..$End | Where-Object { -not (Test-Path -LiteralPath (Join-Path $OutDir ('f_{0:0000}.png' -f $_))) }
}

# 1 2 3 7 8 -> 1-3,7-8
function ConvertTo-Ranges([int[]]$Frames) {
    $out = @(); $a = $Frames[0]
    for ($i = 1; $i -le $Frames.Count; $i++) {
        if ($i -eq $Frames.Count -or $Frames[$i] -ne $Frames[$i - 1] + 1) {
            $out += "$a-$($Frames[$i - 1])"
            if ($i -lt $Frames.Count) { $a = $Frames[$i] }
        }
    }
    $out -join ','
}

try {
    'colab_render.py', 'sombras.py' | ForEach-Object { Copy-Item -LiteralPath (Join-Path $PSScriptRoot $_) -Destination $work }
    $packed = (Join-Path $work 'scene.blend') -replace '\\', '/'
    $py = "import bpy;bpy.ops.file.pack_all();" +
        "m=[i.filepath for i in bpy.data.images if i.source=='FILE' and not i.packed_file];" +
        "assert not m and not bpy.data.libraries, f'sin empaquetar: {m} {list(bpy.data.libraries)}';" +
        "s=bpy.context.scene;print('RANGE',s.frame_start,s.frame_end);" +
        "bpy.ops.wm.save_as_mainfile(filepath='$packed',copy=True,compress=True)"
    $check = if ($SkipCheck) { @() } else { '-P', (Join-Path $PSScriptRoot 'check_scene.py') }
    $log = & $Blender -b $Blend --python-exit-code 1 --python-expr $py @check
    $code = $LASTEXITCODE
    $log | Select-String '^(I|FALLO|AVISO)\|' | ForEach-Object { Write-Output $_.Line }
    if ($code -ne 0) {
        if (-not ($log | Select-String '^FALLO\|')) { $log | Select-Object -Last 15 | Write-Output; throw 'No se pudo empaquetar o revisar la escena.' }
        throw 'La escena no pasa la revision: corregir los FALLO antes de gastar unidades (-SkipCheck para forzar).'
    }
    $range = ($log | Select-String '^RANGE (\d+) (\d+)').Matches[0].Groups
    if (-not $PSBoundParameters.ContainsKey('Start')) { $Start = [int]$range[1].Value }
    if (-not $PSBoundParameters.ContainsKey('End')) { $End = [int]$range[2].Value }

    # La CLI envia cada archivo en una sola peticion y Colab la corta por tiempo si es grande.
    $huella = (Get-FileHash -LiteralPath (Join-Path $work 'scene.blend') -Algorithm SHA256).Hash.ToLower()
    $partes = @()
    $lee = [IO.File]::OpenRead((Join-Path $work 'scene.blend'))
    $bloque = New-Object byte[] (16MB)
    while (($n = $lee.Read($bloque, 0, $bloque.Length)) -gt 0) {
        $partes += 'scene.{0:000}' -f $partes.Count
        $escribe = [IO.File]::Create((Join-Path $work $partes[-1]))
        $escribe.Write($bloque, 0, $n)
        $escribe.Close()
    }
    $lee.Close()

    $total = $End - $Start + 1
    for ($try = 1; ($missing = @(Get-Missing)); $try++) {
        $cuadros = ConvertTo-Ranges $missing
        Write-Output "== frames $cuadros"
        try {
            $session = "render-$PID-$try"
            New-Colab
            foreach ($f in 'colab_render.py', 'sombras.py') { Invoke-Terco { Invoke-Colab 120 upload -s $session $f "/content/$f" } }
            Invoke-Terco { Send-Orden instala }
            foreach ($p in $partes) { Invoke-Terco { Invoke-Colab 300 upload -s $session $p "/content/$p" } }
            Invoke-Terco { Send-Orden render "CUADROS=$cuadros" "ENGINE=$Engine" "BLENDERS=$Blenders" "PARTES=$($partes.Count)" "HUELLA=$huella" }

            $recibido, $fallos, $faltan, $reloj = 0, 0, 1, [Diagnostics.Stopwatch]::StartNew()
            while ($true) {
                # Un corte no para el render: se vuelve a pedir el mismo envio a la misma maquina antes de darla por perdida.
                try {
                    $linea = Send-Orden recoge "RECIBIDO=$recibido" "LOTE=$Chunk" | Tee-Object -Variable dice | Select-String '^ESTADO\|(\d+)\|(\d+)\|(\d+)\|(.*)$'
                    if (-not $linea) { throw "la maquina no dio su estado: $dice" }
                    $envio, $cuantos, $fin = [int]$linea.Matches[0].Groups[1].Value, [int]$linea.Matches[0].Groups[2].Value, $linea.Matches[0].Groups[4].Value.Trim()
                    if ($envio) {
                        Invoke-Colab (120 + 6 * $Chunk) download -s $session /content/envio.zip envio.zip | Out-Null
                        Expand-Archive -LiteralPath (Join-Path $work 'envio.zip') -DestinationPath $OutDir -Force
                        $recibido = $envio
                        $quedan = @(Get-Missing).Count
                        $faltan = $quedan * $reloj.Elapsed.TotalMinutes / ($missing.Count - $quedan)
                        Write-Output ('{0} de {1} cuadros, faltan unos {2:0} min' -f ($total - $quedan), $total, $faltan)
                    }
                    $fallos = 0
                } catch {
                    if (++$fallos -ge 30 -or -not (Test-Colab)) { throw }
                    Write-Warning "$_. La maquina sigue renderizando; se vuelve a conectar."
                    Start-Sleep -Seconds ([math]::Min(60, 10 * $fallos))
                    continue
                }
                if ($fin -and -not $envio) {
                    $dice | Write-Output
                    if ($fin -ne 'bien') { throw "render en Colab: $fin" }
                    break
                }
                if ($cuantos -lt $Chunk -and -not $fin) { Start-Sleep -Seconds ([math]::Min(60, [math]::Max(5, 30 * $faltan))) }
            }
        } catch {
            if ($try -ge 3) { throw }
            Write-Warning "$_. Reintento $try con una maquina nueva."
        } finally {
            Stop-Colab
            $session = $null
        }
    }
    Write-Output "Listo -> $OutDir"
} finally {
    Remove-Item -LiteralPath $work -Recurse -Force
}
