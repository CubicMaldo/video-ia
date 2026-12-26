---
name: video-pacing-edit
description: Edición de ritmo, poda de silencios, J/L cuts, speed-ramping, música adaptativa y sound design en ArtCraft FilmCraft (modo GUI en vivo vía MCP). Universal para cualquier canal/nicho.
---

# Edición y Pacing en FilmCraft (GUI en vivo)

## Reglas del usuario

Etapas y aprobaciones completas en `_shared/WORKFLOW.md`.

- La voz, los sonidos y los textos se montan **en FilmCraft, en pistas separadas y editables** (`_shared/tools/montaje.py` crea el proyecto con el render y la voz, y añade cada sonido y subtítulo como clip suelto). No se pegan al video con ffmpeg.
- El render que entra al timeline va limpio, sin voz ni sonidos incrustados.
- Los sonidos se diseñan por capas y cada una se aprueba antes de la siguiente: primero los propios del mundo del video, después los externos.
- El trabajo termina en el timeline, guardado. **No exportar hasta que el usuario lo pida.**
- Los gráficos extra se proponen; no se añaden sin permiso.

## Orden de trabajo (audio primero)

0. **Esquema previo:** si aún no existe `episodes/<ep>/edit-plan.md`, créalo primero con `video-edit-blueprint` (calibrando nicho, audiencia, `references/` del proyecto y los 4 pilares).
1. **Voz limpia en timeline:** importar `episodes/<ep>/edit/voice.wav` y transcripción local generada con `tools/transcribe.ps1` (timestamps palabra a palabra).
2. **Poda de aire muerto:** eliminar silencios y trabas sin recortar consonantes. **Ninguna respiración audible:** `python _shared/tools/voice-clean.py <voice.wav>` las silencia sin mover los tiempos.
3. **J-cuts y L-cuts:** solapar ligeramente el audio entrante/saliente respecto al corte visual para fluidez continua.
   - *Evitar jump cuts al recortar un tramo de A-roll / cámara:* nunca dejes el salto visual expuesto. **Solapa los dos clips de audio** para que la voz fluya sin corte brusco y **cubre la unión con un plano de *B-roll* en la pista superior (`V2`) encima de ambas capas** (el espectador ve `A-roll → B-roll → A-roll` con audio continuo).
4. **Colocar visuales por beat:** alinear clips (3D, cámara, demos de pantalla, B-roll) y overlays de `motion/` con la tabla `Visual | Voz | SFX` de `episodes/<ep>/script.md`.
   - *B-roll anclado a la voz:* define `edit/broll.json` con `"at"` (frase en `voice.words.json`), `"file"` (o `"url"` solo con `--download`), `"find"` + `"sourceTranscript"` si recortas de un video largo, `"fit"` (`fill`/`fit`/`none`) y `"license"`/`"source"`. Valida con `py ..\_shared\tools\broll.py prepare episodes\<ep>` (y añade `"broll": "broll.json"` en `montaje.json`): `montaje.py` lo pone en **`V2`** sin audio (debajo de subtítulos en `V3`). Prioriza material propio o licenciado.
   - *Entretenimiento:* cortes más rápidos, *speed-ramping* al impacto, SFX expresivos.
   - *Venta B2B / webs / SaaS:* ritmo claro y seguro; deja respirar pruebas en pantalla (demos, métricas, antes/después) para que el comprador alcance a leer.
5. **Sound design y música:**
   - Respaldar transiciones y apariciones UI clave con `assets/sfx/` (ajustado al tono del canal).
   - Música desde `assets/music/` con *ducking* bajo la voz y cortes en seco para pausas de énfasis.
6. **Backup y export (cuando el usuario lo pida):**
   - Ejecutar `tools/backup-scene.ps1` antes de reestructurar secuencias grandes.
   - Exportar a `episodes/<ep>/exports/<nombre>.mp4` con objetivo de audio YouTube: **-14 LUFS integrados** y **True Peak ≤ -1.0 / -1.5 dBTP**. FilmCraft no limita los picos: pasar siempre `tools/master-audio.ps1` después.

## Sincronía con la música (beats y golpes)

FilmCraft y EffectCraft no detectan beats ni BPM: el análisis lo hace HyperFrames y ellos reciben marcadores.

1. **Analizar la canción** (local; no usar `--quality best`, sube el audio a HeyGen y puede cobrar):
   - `npx hyperframes beats <cancion> --json` — beats y `bpmConfidence`.
   - `npx hyperframes audio <cancion> --only sections,onsets,moments --json` — secciones, golpes y momentos fuertes.
2. **Marcar:** pasar los tiempos elegidos a la línea de tiempo con `markers.add` (FilmCraft) o `comp.addMarker` (EffectCraft).
3. **Alinear:** el movimiento que aterriza en un golpe empieza 40–190 ms antes; una reacción, 0–45 ms después. La densidad de cortes sigue la energía (planos lentos en verso, un plano por beat fuerte en el coro).
4. **Música calmada:** no fiarse de los beats (puede inventar un ritmo o dar el doble de tempo); cortar por frase y cambios de energía.

`keys.audioToKeyframes` de EffectCraft sirve para animar según el volumen, no para localizar beats.

## Verificación obligatoria tras exportar

Correr `tools/qa-export.ps1 -VideoPath <export.mp4>` y revisar la salida con `video-jury`.
