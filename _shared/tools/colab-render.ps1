<#
.SYNOPSIS
Renderiza un .blend en una GPU de Google Colab (unidades de la suscripcion) via google-colab-cli en WSL.
.DESCRIPTION
Blender trabaja en la maquina en segundo plano y aqui se van descargando los cuadros terminados: la GPU no espera a las descargas y un corte de conexion no para el render.
Solo se piden los cuadros que faltan en -OutDir.
Busca rapido la GPU pedida (sin el doble reintento lento de colab-cli) y, si tras -WaitGpuMinutes sigue sin capacidad, pasa a -FallbackGpu (por defecto T4 High-RAM -> T4 estandar) con render_quieto, persistent data y escalado dinamico de Blenders sin perdida de calidad.
.EXAMPLE
tools\colab-render.ps1 -Blend episodes\test-02-mc\blender\test-02-mc.blend -Gpu L4
.EXAMPLE
tools\colab-render.ps1 -Blend episodes\ep05-pechera\blender\render_final\ep05-pechera.blend -Gpu L4 -WaitGpuMinutes 10 -FallbackGpu T4
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$Blend,
    [int]$Start,
    [int]$End,
    [ValidateSet('T4', 'L4', 'G4', 'A100', 'H100')][string]$Gpu = 'T4',
    [ValidateSet('auto', '', 'T4', 'L4', 'G4', 'A100', 'H100')][string]$FallbackGpu = 'auto',
    [int]$WaitGpuMinutes = 8,
    [switch]$NoHighMem,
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

# Captura salida + stderr sin que ErrorActionPreference='Stop' aborte en la primera linea de stderr.
function Invoke-ColabCapture([int]$Limit, [string]$EnvPrefix = '') {
    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    try {
        $cmd = if ($EnvPrefix) { "exec env $EnvPrefix timeout `"`$0`" colab `"`$@`"" } else { 'exec timeout "$0" colab "$@"' }
        $raw = & wsl.exe --cd $work -e bash -lc $cmd $Limit @args 2>&1
        $code = $LASTEXITCODE
    } finally {
        $ErrorActionPreference = $prev
    }
    $lines = @($raw | ForEach-Object { "$_" })
    [pscustomobject]@{ Code = $code; Lines = $lines; Text = ($lines -join "`n") }
}

function Get-ColabSessions {
    $r = Invoke-ColabCapture 60 '' 'sessions'
    $active = @($r.Lines | Where-Object { $_ -match '^\[(?!colab\])[^\]]+\]\s+\S+' })
    [pscustomobject]@{ Ok = ($r.Code -eq 0); Active = $active; Text = $r.Text }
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

function Stop-ColabTarget([string]$Target) {
    if (-not $Target) { return }
    $r = Invoke-ColabCapture 120 '' 'stop' '-s' $Target
    if ($r.Lines) { $r.Lines | Write-Host }
    if ($r.Code -ne 0) { Write-Warning "No se pudo cerrar $Target; revisa 'colab sessions' para no gastar unidades." }
}

# Limpia cualquier sesion huerfana ([?] endpoint) o nuestra propia sesion tras un timeout en `colab new`.
function Clear-OrphanSession([string[]]$KnownBefore) {
    $s = Get-ColabSessions
    if (-not $s.Ok) { return }
    foreach ($line in $s.Active) {
        if ($KnownBefore -contains $line) { continue }
        if ($line -match '^\[([^\]]+)\]\s+(\S+)') {
            $name, $ep = $Matches[1], $Matches[2]
            if ($name -eq $session) {
                Stop-ColabTarget $session
            } elseif ($name -eq '?') {
                Write-Warning "Limpiando sesion huerfana en servidor ($ep) tras timeout de asignacion."
                Stop-ColabTarget $ep
            }
        }
    }
}

# Pide la GPU con sondeos cortos (COLAB_CLI_ASSIGN_RETRIES=0, UUID nuevo en cada intento) para cazar huecos de L4 rapido.
# Si no sale en -WaitGpuMinutes, pasa a -FallbackGpu (T4 High-RAM -> T4 estandar).
function New-Colab {
    $antes = Get-ColabSessions
    if ($antes.Ok -and $antes.Active.Count -gt 0) {
        $lista = $antes.Active -join "`n  "
        throw "Ya hay una sesion activa en Colab (Colab permite una sola GPU a la vez):`n  $lista`nCierrala primero con: wsl -e bash -lc 'colab stop --all'"
    }

    $fb = if ($FallbackGpu -eq 'auto') { if ($Gpu -ne 'T4') { 'T4' } else { '' } } else { $FallbackGpu }
    if ($fb -eq $Gpu) { $fb = '' }
    $waitPrimary = if (-not $PSBoundParameters.ContainsKey('WaitGpuMinutes') -and -not $fb) { 60 } else { [math]::Max(1, $WaitGpuMinutes) }

    $targets = @([pscustomobject]@{ Gpu = $Gpu; HighMem = (-not $NoHighMem -and $Gpu -ne 'L4'); Minutes = $waitPrimary })
    if ($fb) {
        $targets += [pscustomobject]@{ Gpu = $fb; HighMem = (-not $NoHighMem -and $fb -ne 'L4'); Minutes = 60 }
    }

    for ($ti = 0; $ti -lt $targets.Count; $ti++) {
        $t = $targets[$ti]
        $hasFallback = ($ti + 1) -lt $targets.Count
        $useHighMem = $t.HighMem
        $sw = [Diagnostics.Stopwatch]::StartNew()
        $attempt = 0
        $consec412 = 0
        $highMemFails = 0

        while ($true) {
            $attempt++
            $cliArgs = @('new', '-s', $session, '--gpu', $t.Gpu)
            if ($useHighMem) { $cliArgs += '--high-mem' }
            $label = if ($useHighMem) { "$($t.Gpu) High-RAM" } else { $t.Gpu }

            # COLAB_CLI_ASSIGN_RETRIES=0 evita el backoff interno de 10+20+40s con el mismo nbh;
            # cada POST ya espera ~30s en Google, asi sondeamos 3-4x mas rapido con UUID fresco.
            $res = Invoke-ColabCapture 95 'COLAB_CLI_ASSIGN_RETRIES=0 COLAB_CLI_REQUEST_TIMEOUT=60' @cliArgs
            if ($res.Code -eq 0) {
                $res.Lines | Write-Host
                Write-Host ("GPU asignada: {0} en {1:0}s (intento {2})" -f $label, $sw.Elapsed.TotalSeconds, $attempt)
                return $label
            }

            $txt = $res.Text
            $esTimeout = ($res.Code -eq 124) -or ($txt -match 'timed out|ReadTimeout')
            if ($esTimeout) { Clear-OrphanSession $antes.Active }

            # 400: GPU o forma no permitida en la cuenta -> no insistir.
            if ($txt -match 'rejected accelerator|HTTP 400') {
                if ($useHighMem) {
                    Write-Warning "$label no disponible en esta cuenta; probando $($t.Gpu) estandar."
                    $useHighMem = $false
                    continue
                }
                Write-Warning "Colab rechazo $($t.Gpu) (sin cuota o acceso en la cuenta)."
                break
            }

            # 412: otra sesion abierta o limite temporal de la cuenta.
            if ($txt -match 'Allocation refused|precondition failed|412') {
                $ahora = Get-ColabSessions
                if ($ahora.Ok -and $ahora.Active.Count -gt 0) {
                    $lista = $ahora.Active -join "`n  "
                    throw "Colab devolvio 412 porque hay una sesion activa:`n  $lista"
                }
                if ($useHighMem) {
                    Write-Warning "$label rechazado (412); probando $($t.Gpu) estandar."
                    $useHighMem = $false
                    continue
                }
                $consec412++
                if ($hasFallback -and $consec412 -ge 2) {
                    Write-Warning "$($t.Gpu) devolvio 412 dos veces seguidas (limite/capacidad); cambiando a $($targets[$ti + 1].Gpu)."
                    break
                }
                $razon = '412 limite/capacidad'
            } elseif ($esTimeout) {
                $razon = 'timeout'
            } elseif ($txt -match 'HTTP (50\d)') {
                $razon = "HTTP $($Matches[1]) sin capacidad"
            } else {
                $resumen = ($res.Lines | Select-Object -Last 2) -join ' | '
                $razon = if ($resumen) { $resumen } else { "exit $($res.Code)" }
            }

            # Si T4 High-RAM no sale tras 2 intentos, bajar a T4 estandar enseguida en lugar de esperar.
            if ($useHighMem) {
                $highMemFails++
                if ($highMemFails -ge 2) {
                    Write-Warning "$label sin capacidad tras $highMemFails intentos; cambiando a $($t.Gpu) estandar."
                    $useHighMem = $false
                    continue
                }
            }

            if ($sw.Elapsed.TotalMinutes -ge $t.Minutes) {
                if ($hasFallback) {
                    Write-Warning "$($t.Gpu) sin capacidad tras $($t.Minutes) min ($attempt intentos); cambiando a $($targets[$ti + 1].Gpu) optimizado."
                }
                break
            }

            $baseEspera = if ($consec412 -gt 0) { 25 } elseif ($sw.Elapsed.TotalMinutes -lt 4) { 10 } else { 18 }
            $espera = $baseEspera + (Get-Random -Minimum 0 -Maximum 11)
            $quedanSeg = [int][math]::Ceiling(($t.Minutes * 60) - $sw.Elapsed.TotalSeconds)
            if ($quedanSeg -le 0) {
                if ($hasFallback) {
                    Write-Warning "$($t.Gpu) sin capacidad tras $($t.Minutes) min ($attempt intentos); cambiando a $($targets[$ti + 1].Gpu) optimizado."
                }
                break
            }
            $espera = [math]::Min($espera, $quedanSeg)
            Write-Warning ("{0} no disponible ({1}) · intento {2} · {3:0.1}/{4} min; reintento en {5}s." -f $label, $razon, $attempt, $sw.Elapsed.TotalMinutes, $t.Minutes, $espera)
            Start-Sleep -Seconds $espera
        }
    }

    throw "No se pudo conseguir GPU en Colab ($($targets.Gpu -join ' -> '))."
}

function Send-Orden([string]$Orden) {
    $vars = @("ORDEN=$Orden") + $args | ForEach-Object { '--env', $_ }
    Invoke-Colab 120 exec -s $session -f colab_render.py --timeout 100 @vars
}

# Falso solo si el servidor contesta y la maquina ya no esta en su lista.
function Test-Colab {
    $s = Get-ColabSessions
    (-not $s.Ok) -or $s.Text.Contains("[$session]")
}

function Stop-Colab {
    Stop-ColabTarget $session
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
    'colab_render.py', 'sombras.py', 'render_quieto.py' | ForEach-Object { Copy-Item -LiteralPath (Join-Path $PSScriptRoot $_) -Destination $work }
    $packed = (Join-Path $work 'scene.blend') -replace '\\', '/'
    $py = "import bpy;bpy.ops.file.pack_all();" +
        "m=[i.filepath for i in bpy.data.images if i.source=='FILE' and not i.packed_file];" +
        "assert not m and not bpy.data.libraries, f'sin empaquetar: {m} {list(bpy.data.libraries)}';" +
        "s=bpy.context.scene;print('RANGE',s.frame_start,s.frame_end);print('ENGINE',s.render.engine);" +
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
    $engMatch = $log | Select-String '^ENGINE (\S+)'
    $sceneEngine = if ($engMatch) { $engMatch.Matches[0].Groups[1].Value } else { '' }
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
            $gpuUsada = New-Colab
            # Sube colab_render.py primero y arranca la instalacion de Blender de inmediato en paralelo con el resto.
            Invoke-Terco { Invoke-Colab 120 upload -s $session 'colab_render.py' '/content/colab_render.py' }
            Invoke-Terco { Send-Orden instala }
            foreach ($f in 'sombras.py', 'render_quieto.py') { Invoke-Terco { Invoke-Colab 120 upload -s $session $f "/content/$f" } }
            foreach ($p in $partes) { Invoke-Terco { Invoke-Colab 300 upload -s $session $p "/content/$p" } }
            Invoke-Terco { Send-Orden render "CUADROS=$cuadros" "ENGINE=$Engine" "SCENE_ENGINE=$sceneEngine" "BLENDERS=$Blenders" "PARTES=$($partes.Count)" "HUELLA=$huella" }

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
                        $hechosAhora = $missing.Count - $quedan
                        $faltan = if ($hechosAhora -gt 0) { $quedan * $reloj.Elapsed.TotalMinutes / $hechosAhora } else { 1 }
                        Write-Output ('{0} de {1} cuadros ({2}), faltan unos {3:0} min' -f ($total - $quedan), $total, $gpuUsada, $faltan)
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
    Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue
}
