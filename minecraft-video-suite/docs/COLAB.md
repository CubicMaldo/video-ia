# Render de Blender en Google Colab

Renderiza las escenas `.blend` en una GPU de Google usando las unidades de la suscripción Google AI Pro, sin pago por uso. Solo mueve Blender: HyperFrames, ArtCraft, el montaje y el audio siguen en la PC.

## Para qué sirve

- Deja la PC libre mientras se renderiza.
- Da acceso a GPUs con más memoria que la RTX 2050 (4 GB), útil para escenas pesadas o en Cycles.

Medido con `test-02-mc` (EEVEE, 1080x1920) el 2026-12-19:

| Máquina | Prueba | Tiempo de render |
|---|---|---|
| PC (RTX 2050) | mediana por frame | unos 2,5 s |
| Colab T4 | 1 frame | 140 s |
| Colab T4 | 20 frames | 196 s |
| Colab L4 | 20 frames | 64 s (143 s de principio a fin) |

Los tiempos de Colab incluyen el arranque de Blender. La L4 fue unas 3 veces más rápida que la T4, así que es la opción recomendada.

### Sombras fijas

EEVEE rehace las sombras en cada una de las muestras del cuadro cuando un objeto tiene textura con transparencia (plantas, armaduras, criaturas). `_shared/tools/sombras.py` le da esas sombras con una copia invisible, opaca y con los huecos recortados, y así se calculan una sola vez. Lo usan Colab y `lamina-final`, y no guarda nada en el `.blend`.

Medido con `ep04-sift` a calidad final (1080x1920, 48 muestras) el 2026-12-24, en segundos por cuadro:

| Cuadro | L4 antes | L4 ahora | PC ahora |
|---|---|---|---|
| 60 | 8,1 | 3,1 | 4,2 |
| 700 | 11,5 | 2,4 | 4,9 |
| 2400 | 8,8 | 2,9 | 6,8 |
| 3080 (casa con vidrio) | 8,0 | 7,0 | sin medir |

Los tiempos de la L4 son de la primera versión de `sombras.py`; la actual no se ha medido en una L4.

La imagen es casi idéntica, no idéntica. Comparados 20 cuadros de `ep04-sift`, uno por toma, a 540x960: 19 no pasan de 11 niveles de diferencia sobre 255 en ningún píxel; el peor (cuadro 600) llega a 26 en los bordes de una planta, con 56 píxeles de 518.400 por encima de 5.

Lo que deja pasar la luz (vidrio, humo, líquidos) sigue con la sombra de siempre, por eso ahí se gana poco. En la PC y a calidad final, el cuadro 600 de `ep04-sift` bajó de 50 a 4,2 s al quitársela al ichor y a los copos. En una T4, la pradera (529-615) pasó de 46-48 s por cuadro a 4-5 s con sombra opaca en el ichor y sin sombra en los copos. `check_scene.py` avisa de cada plano que la tiene y dice cómo quitarla. Si en el registro sale «las sombras no caben en la memoria», esa toma sigue sola con las sombras de siempre, más lentas; no hay que hacer nada.

En una T4, 24 cuadros seguidos de esa escena (2572-2595) fueron a unos 6-8 s cada uno, después de unos 2 minutos y medio hasta el primero. Con la casa con vidrio, que sigue con sombra translúcida, 205 cuadros (planos 18 y 22) tardaron unos 40 minutos de principio a fin.

## Instalación (una sola vez)

La [CLI oficial](https://github.com/googlecolab/google-colab-cli) no soporta Windows, así que corre en WSL Ubuntu. Con `uv` instalado dentro de WSL:

```powershell
wsl -e bash -lc "uv tool install google-colab-cli --with keyrings.alt"
```

```powershell
wsl -e bash -lc "colab usage"
```

El segundo comando pide abrir un enlace, entrar con la cuenta que tiene la suscripción y pegar el código. Al terminar muestra el saldo.

`keyrings.alt` es necesario porque WSL no tiene llavero: sin él la CLI pide el código en cada comando. El token queda **sin cifrar** en el usuario de WSL e incluye permisos de Colab y Google Cloud. Se borra con `colab logout`.

## Uso

El render final de un episodio se lanza con `mc_shots.py colab`, que construye la escena con el look, elige la carpeta y repite solo los cuadros que cambiaron:

```powershell
python tools\mc_shots.py episodes\ep01-slug colab
```

Para otra escena, desde `minecraft-video-suite`:

```powershell
powershell -ExecutionPolicy Bypass -File tools\colab-render.ps1 -Blend episodes\test-02-mc\blender\test-02-mc.blend -Gpu L4
```

| Parámetro | Por defecto | Uso |
|---|---|---|
| `-Start`, `-End` | rango de la escena | Renderizar solo un tramo |
| `-Gpu` | `T4` | `T4`, `L4`, `G4`, `A100`, `H100` (según la suscripción) |
| `-FallbackGpu` | `auto` (`T4` si `-Gpu` no es `T4`) | GPU de respaldo si la pedida sigue sin capacidad tras `-WaitGpuMinutes`; `''` para esperar solo la pedida |
| `-WaitGpuMinutes` | `8` (o `60` sin respaldo) | Minutos sondeando la GPU pedida antes de cambiar al respaldo |
| `-NoHighMem` | desactivado | Por defecto se pide `--high-mem` en `T4` (51 GB RAM y 8 vCPU para correr 2 Blender); si no hay cupo cae solo a `T4` estándar |
| `-Engine` | el de la escena | `CYCLES` o `BLENDER_EEVEE_NEXT` (detecta `CYCLES` del `.blend` aunque no se pase) |
| `-Chunk` | 50 | Frames por descarga, como mucho |
| `-Blenders` | 2 | Máximo de Blender en paralelo; `colab_render.py` mide RSS, RAM libre, VRAM y uso de GPU tras el primer cuadro antes de lanzar más |
| `-OutDir` | `render_colab` junto al `.blend` | Carpeta de los PNG |

El script empaqueta las texturas en una copia de la escena (el original no se toca), crea la máquina e instala Blender 4.5.18 al vuelo (`curl | tar`) mientras sube la escena en partes de 16 MB. Dentro de Blender se aplican sin pérdida de calidad: `render_quieto` por toma, `use_persistent_data`, PNG `RGB` en escenas opacas, compositor en GPU (`FULL`), caché compartida de shaders y compilación paralela (`--gpu-compilation-subprocesses`). Al acabar cierra la sesión.

**Reanudar:** solo se piden los frames que faltan en la carpeta, aunque estén salteados. Si cambias la escena, borra `render_colab` o usa otro `-OutDir`; si no, quedan frames viejos mezclados.

## Saldo y sesiones

Una sesión abierta gasta unidades aunque no renderice.

```powershell
wsl -e bash -lc "colab usage; colab sessions"
```

```powershell
wsl -e bash -lc "colab stop -s NOMBRE"
```

Consumo medido: T4 1,32 unidades por hora y L4 2,73. Como la L4 tardó la tercera parte, cada frame le sale más barato. El saldo tarda en actualizarse. Con saldo en cero, Colab aplica las reglas del plan gratuito, que prohíben el control remoto.

## Problemas conocidos

- **EEVEE renderiza por CPU.** La máquina trae las librerías EGL de NVIDIA sin registrar y Blender cae en Mesa: no entrega frames en varios minutos. `_shared/tools/colab_render.py` escribe `/usr/share/glvnd/egl_vendor.d/10_nvidia.json` para corregirlo y aborta si la GPU no se usa.
- **Se pierde la conexión y la CLI queda colgada** con la máquina encendida. Pasó 2 veces en un render de 781 frames. El script corta el comando al cumplirse su límite y vuelve a conectar con la misma máquina, que mientras tanto sigue renderizando. Solo pide otra (hasta 3 en total) si Google ya la cerró.
- **Google no da la máquina L4** (error `HTTP 503` por falta de capacidad en el pool de L4). Antes `colab-cli` reintentaba 3 veces por dentro (`10+20+40 s`) y el script dormía otros 2 min encima (~5,5 min por ciclo). Ahora se desactiva el backoff interno (`COLAB_CLI_ASSIGN_RETRIES=0`, UUID nuevo por intento) y se sondea cada 10–20 s; si tras `-WaitGpuMinutes` (8 min por defecto) no aparece L4, pasa automáticamente a `T4 --high-mem` (y si no hay, a `T4` estándar) con todas las optimizaciones sin pérdida.
- **Una sola GPU a la vez por cuenta.** Antes daba `412` y reintentaba horas; ahora revisa `colab sessions` al inicio y avisa al instante qué sesión está abierta. También limpia sesiones huérfanas `[?]` si un `colab new` caduca por timeout.
- **Texturas sin empaquetar o librerías enlazadas.** El script se detiene antes de crear la máquina.

`colab-mcp`, que está en `.mcp.json` pero desactivado en `_shared/claude-settings.json`, es otra cosa: conecta el agente con un notebook abierto en el navegador. Este script no lo usa.
