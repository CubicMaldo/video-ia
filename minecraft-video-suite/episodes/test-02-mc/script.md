# Guion y Plan Visual — test-02-mc

Vertical `1080×1920 @ 30 fps` · ~27 s · sin voz. "Texto" sustituye a Voz.
Cámara lenta declarada: la mecha real (1.5 s) dura 6.2 s en pantalla (×4.1). La barra lo dice: `CÁMARA LENTA ×4`.

## Tomas en Blender (`blender/test-02-mc.blend`)

- **Toma A (frames 1–315):** el jugador tala un roble; el Creeper entra, se detiene a 3 bloques, se agacha (anticipación), se hincha y parpadea. El jugador oye el siseo, salta y gira (take de caricatura) y se queda congelado con los brazos arriba. El Creeper llega al máximo en blanco.
- **Toma B (frames 401–780):** misma posición a la ignición. El jugador gira, se inclina hacia delante y esprinta; cruza el anillo de 7 bloques; el Creeper se desinfla y deja de parpadear, mira a los lados (gira el cuerpo, sin cara). El jugador se detiene, se gira y salta con un brazo arriba.

Actuación solo con silueta, anticipación, squash/stretch sutil (Creeper) y poses mantenidas 0.3–0.5 s. Brazos y piernas rígidos desde hombro/cadera (huesos `Lower` sin doblar).

## Beats

| # | Tiempo | Plano (Blender) | HUD (plantilla) | Texto | SFX |
| :- | :-- | :-- | :-- | :-- | :-- |
| 1 | 0.0–2.5 | **S1** gran angular 24 mm a ras de hierba: Creeper en primer término de espaldas, caminando hacia el jugador que tala el roble. Deriva lateral lenta. | `d1` hook | `1.5 SEGUNDOS` / `para salvarte` | `whooshes/deep-whoosh-1` al 0.0 · golpes de hacha (`ui/click_003`) |
| 2 | 2.5–4.3 | **S2** sobre el hombro del Creeper (35 mm): llega a 3 bloques, se detiene, se agacha. | `d2` flecha al Creeper | `3 BLOQUES` | `ui/click_002` al 3.0 · `ui/switch_001` al detenerse |
| 3 | 4.3–7.0 | **S3** plano medio del jugador (34 mm): siseo, anticipación, salto con giro de 180°, aterriza con brazos arriba y tiembla. | `c4` barra de mecha (persistente hasta 10.5) | `MECHA 1.50 s` · `CÁMARA LENTA ×4` | `risers/dark-riser` arranca 4.3 · hiss (pitch −3 st) |
| 4 | 7.0–10.5 | **S4** contraplano desde detrás del jugador (38 mm, dolly-in): el Creeper de frente se hincha y parpadea cada vez más rápido. Último frame en blanco. | `c4` llega a `0.00 s` | — | tick `ui/tick_001` acelerando · riser al máximo |
| 5 | 10.5–13.5 | Flash blanco 2 frames → freeze del último frame de S4 desenfocado y oscurecido (modo blur `E1`). | `c1` choque | `43 Daño` / `20 Vida` | **una** explosión `impacts/` con pitch −5 st (slow-mo, regla #8) · `ui/switch_001` al chocar |
| 6 | 13.5–14.3 | Rebobinado: S4 en reversa ×4 con `glitch`. | `d1` separador | `OTRA VEZ` / `pero corre` | `whooshes/backwards-whoosh` · `ui/glitch_001` |
| 7 | 14.3–19.3 | **S5** picado alto (24 mm) que sube: anillo blanco-cian de 7 bloques alrededor del Creeper; el jugador esprinta hacia cámara y lo cruza en 17.2; el Creeper se desinfla. | `c4` se congela en `0.79 s` → `CANCELADA`; `d2` flecha al anillo | `7 BLOQUES` | `whooshes/melee-combat-whoosh` al arrancar · `ui/media-game-fx-short-uplifting` al cancelar |
| 8 | 19.3–22.5 | **S6** héroe contrapicado (50 mm): el jugador se gira y salta con el brazo arriba; el Creeper al fondo mira a los lados. | — | — | `ui/pop-up-sound` en el salto |
| 9 | 22.5–27.0 | S6 continúa desenfocado y oscurecido (E1). | `a4` polaroid | `CREEPER` · `Mecha 30 ticks` · `Daño 43` · `Huye a 7 bloques` | `ui/drop_002` + `ui/click_002` por fila |

Interrupciones de patrón (máx. 3.5 s entre una y otra): 0.0 · 2.5 · 3.0 · 4.3 · 7.0 · 8.8 · 10.5 · 11.0 · 13.5 · 14.3 · 17.2 · 19.3 · 22.5 · 24.0.

Texto total en pantalla: ~28 palabras.

## Pasada de retención (script-retention)

| Punto | Por qué me iría | Arreglo |
| :-- | :-- | :-- |
| 0–2.5 | "otro video del Creeper" | el Creeper entra en primer término de espaldas: el espectador sabe algo que el jugador no |
| 7–10.5 | 3.5 s de espera | parpadeo que acelera + ticks que aceleran + dolly-in |
| 10.5–13.5 | parece el final | el `c1` castiga; a los 13.5 rebobina: el video cambia de pregunta ("¿y si corre?") |
| 19.3–27 | el dato ya se vio | pose de victoria cómica + tarjeta guardable |

## Overlays HUD (render de cada variante en `motion/<plantilla>/`)

| Variante (`.ecproj`) | Plantilla base | Entra | Dura | Encima de |
| :-- | :-- | :-- | :-- | :-- |
| `d1-hook` | `d1-location-title` | 0.0 | 2.5 | S1 |
| `d2-3-bloques` | `d2-player-nametag-callout` | 2.5 | 1.8 | S2 |
| `c4-mecha-a` | `c4-progress-xp-bar` | 4.3 | 6.2 | S3 + S4 (barra arriba, y 300–450) |
| `c1-43-vs-20` | `c1-mob-vs-mob-clash` | 10.5 | 3.0 | freeze S4 desenfocado (pantalla completa) |
| `d1-otra-vez` | `d1-location-title` | 13.5 | 0.8 | S4 en reversa |
| `c4-mecha-b` | `c4-progress-xp-bar` | 14.3 | 5.0 | S5 |
| `d2-7-bloques` | `d2-player-nametag-callout` | 16.5 | 2.8 | S5 |
| `a4-creeper-card` | `a4-mob-stats-polaroid` | 22.5 | 4.5 | S6 desenfocado |

## Música (crédito obligatorio en la descripción)

"Suspense and Tension-stem-10-30sec" de 3minutetunes, CC BY 3.0 (https://www.jamendo.com/track/1172858). Cama a -24 dB.

## Pendientes (sin empezar, acordados el 2026-12-19)

1. Transiciones de los efectos: varios overlays salen de golpe; darles salida propia y unir mejor los cambios de plano.
2. Presets: dejar esas entradas y salidas en las plantillas de `assets/hud-templates/`. Probado: en EffectCraft, una capa de ajuste con `Transform` (`ADBE Geometry2`) anima todo el gráfico, incluido el alfa, sin tocar los controles de Essential Graphics. Antes de editar, respaldar con `tools/backup-scene.ps1`.
3. Partículas en Blender (no urgente): la explosión es solo flash y sonido.
4. Versión horizontal: reencuadrar cámaras, volver a renderizar y recomponer HUD a 1920×1080.
