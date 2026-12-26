# Análisis de estilo: @illdari (`Illdari` — Instagram / X `@Illdari_M`)

> **Método (2026-12-23):** curación pública (`clubedomotion.com` + Instagram + X `@Illdari_M`) + descarga pública vía `yt-dlp` sin cookies (**`3` videos** en `references/01_ui-motion-60fps/illdari/raw/`: 2 Reels IG + 1 video X `60 fps` creado con IA) + **`6` *spritesheets* reales** con `tools/make-ref-sheets.py` (`sheets/analysis.csv`) + medición de actividad visual con `_shared/tools/tempo.py`.
> - **Nota transparente:** `DbyW3JxMK9X` (*Spotify hire me*, `8.7 s`, `60 fps`) devolvió respuesta vacía sin login en `yt-dlp`, así que sus notas provienen de la ficha pública de `clubedomotion.com` (sin sheet local).
> - **Hojas de cálculo incluidas:** [reels.csv](reels.csv) (`4` filas, `3` con sheet local) · [beats.csv](beats.csv) (`14` beats verificados sobre los sheets reales).

---

## 1. Perfil y muestra medida (`2026-12-23`)

- **Handle:** `@illdari` (IG) / `@Illdari_M` (X) · *"Buttery smooth motion designer"*.
- **Loudness medido:** `-14.3` a `-14.6 LUFS`.

| Pieza | Duración | FPS | Cortes (`>0.18`) | `tempo.py` mediana | `< 1 %` quieto | `≥ 8 %` activo | Nota clave |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **`x_2135124193016434688`** *(Strava map concept, Opus 5.6)* | `20.21 s` | **`60`** | **`2`** (`5.9/m`) | **`17.1 %`** | **`6.3 %`** | **`66.0 %`** | **Benchmark directo para `candela-promo`:** mapa oscuro 3D inclinado + ruta viva + iPhone 3D girando 180° + blur direccional |
| **`DeZVKpSM6D-`** *(Spotify 3D globe lyrics, `446 K` plays)* | `25.64 s` | `30` | `8` (`18.7/m`) | **`14.7 %`** | `11.8 %` | **`71.8 %`** | Buscador UI → clic con corte de música → globo 3D de texto + fotos reales → salida en persiana/grid |
| **`Ddb3luis5ac`** *(30 Motion tips — gooey)* | `29.57 s` | `60` | `2` (`4.1/m`) | `1.2 %` *(pantalla AE)* | `47.9 %` | `11.6 %` | Resultado primero (`0–5 s`), luego receta técnica en AE |

---

## 2. Las 5 reglas de fluidez de `@illdari` (y comparación directa Strava vs. `candela-promo-v2`)

1. **Cada escena nace físicamente de una pieza de la anterior (*morph en cadena*):** en el concepto Strava (`x_2135124193016434688`), el botón circular `Run` cae al mapa oscuro y **se convierte** en el pin activo (`00:04.2 → 00:05.0`), la ruta lleva a un barrido vertical naranja (`00:09.6`), del logo sube un **iPhone 3D real** (`00:12.2`), gira 180° con motion blur (`00:13.0`) enseñando la misma ruta dentro de la pantalla, y un aro naranja en órbita cierra hacia el texto blanco final (`00:15.1 → 00:16.4`).
2. **Inmersión en 3D dentro del mapa (no 2D cenital con tarjetitas al lado):** a diferencia de `candela-promo-v2` (mapa 2D plano + 2 tarjetas flotando al costado → `2.4 %` de actividad visual), Strava inclina el mapa en **perspectiva 3D real**, dibuja la ruta con cámara persiguiendo el avance, coloca pines/trofeos sobre el recorrido y deja el HUD translúcido en el tercio inferior (`17.1 %` de actividad visual).
3. **Elementos entran y salen por desenfoque + *tint blur* de marca:** en cambios grandes (`DeZVKpSM6D-` `00:01.6–00:02.1`, Strava `00:09.6–00:10.1`), un barrido de desenfoque teñido al color de marca limpia el lienzo antes de mostrar la siguiente UI — nunca dos titulares grandes cruzándose con blur uno encima del otro.
4. **Hover por proximidad del cursor + anillo de clic con pico temprano:** en `DeZVKpSM6D-` (`00:04.2–00:05.8`), las filas borrosas de Spotify enfocan al acercarse el cursor antes del clic.
5. **Curva única con pico temprano y cola larga + keyframe medio continuo:** evita paradas muertas en mitad de un plano; el movimiento se frena suavemente mientras el siguiente evento ya arrancó.

---

## 3. Cómo replicarlo en `agency-video-suite` (sin After Effects)

- **EffectCraft (`9877` / `.ectemplate`):** cámara 3D sobre el mapa, *motion blur* direccional/rotacional real en el giro del teléfono y barridos de desenfoque teñido al color de marca.
- **HyperFrames (`60 fps`):** catálogo `vfx-iphone-device` (GLTF iPhone 15 Pro Max con HTML-in-Canvas en la pantalla), `parallax-device-dive`, `motion-kit` (`AM.directionalBlur`, `AM.rackFocus`, `AM.sharedMorph`, `AM.cursorArc`) y mapa real inclinado en `.am-persp`.
- **Filtro Anti-Slop:** evitar glows neón morados/verdes saturados (como el flash violeta de `DeZVKpSM6D-` `00:01.6`); conservar el desenfoque limpio teñido solo con el acento oficial de la marca del cliente y respetar el contraste ≥ 4.5:1.
