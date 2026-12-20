# Render de Blender en Google Colab

Renderiza las escenas `.blend` en una GPU de Google usando las unidades de la suscripción Google AI Pro, sin pago por uso. Solo mueve Blender: HyperFrames, ArtCraft, el montaje y el audio siguen en la PC.

## Para qué sirve

- Deja la PC libre mientras se renderiza.
- Da acceso a GPUs con más memoria que la RTX 2050 (4 GB), útil para escenas pesadas o en Cycles.
- En escenas ligeras con EEVEE la ventaja de velocidad es pequeña o nula.

Medido con `test-02-mc` (EEVEE, 1080x1920) el 2026-12-19:

| Máquina | Prueba | Tiempo de render |
|---|---|---|
| PC (RTX 2050) | mediana por frame | unos 2,5 s |
| Colab T4 | 1 frame | 140 s |
| Colab T4 | 20 frames | 196 s |
| Colab L4 | 20 frames | 64 s (143 s de principio a fin) |

Los tiempos de Colab incluyen el arranque de Blender. La L4 fue unas 3 veces más rápida que la T4, así que es la opción recomendada.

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

Desde `minecraft-video-suite`:

```powershell
powershell -ExecutionPolicy Bypass -File tools\colab-render.ps1 -Blend episodes\test-02-mc\blender\test-02-mc.blend -Gpu L4
```

| Parámetro | Por defecto | Uso |
|---|---|---|
| `-Start`, `-End` | rango de la escena | Renderizar solo un tramo |
| `-Gpu` | `T4` | `T4`, `L4`, `G4`, `A100`, `H100` (según la suscripción) |
| `-Engine` | el de la escena | `CYCLES` o `BLENDER_EEVEE_NEXT` |
| `-Chunk` | 50 | Frames por bloque |
| `-OutDir` | `render_colab` junto al `.blend` | Carpeta de los PNG |

El script empaqueta las texturas en una copia de la escena (el original no se toca), crea la máquina, instala Blender 4.5.18, renderiza por bloques, descarga cada uno y cierra la sesión.

**Reanudar:** los bloques cuyos frames ya existen se saltan. Si cambias la escena, borra `render_colab` o usa otro `-OutDir`; si no, quedan frames viejos mezclados.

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

- **EEVEE renderiza por CPU.** La máquina trae las librerías EGL de NVIDIA sin registrar y Blender cae en Mesa: no entrega frames en varios minutos. `tools/colab_render.py` escribe `/usr/share/glvnd/egl_vendor.d/10_nvidia.json` para corregirlo y aborta si la GPU no se usa.
- **Se pierde la conexión y la CLI queda colgada** con la máquina encendida. Pasó 2 veces en un render de 781 frames. El script corta el comando al cumplirse el límite (`600 + 6 × Chunk` segundos), intenta descargar el bloque y, si no está, reintenta con otra máquina (hasta 3 veces).
- **Asignación lenta.** Pedir la máquina puede tardar varios minutos o fallar con servicio no disponible. Vuelve a lanzar el script.
- **Texturas sin empaquetar o librerías enlazadas.** El script se detiene antes de crear la máquina.

`colab-mcp`, que está en `.mcp.json`, es otra cosa: conecta el agente con un notebook abierto en el navegador. Este script no lo usa.
