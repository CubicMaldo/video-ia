# Flujo de producción de Agency Video Suite (Webs & SaaS)

Las etapas, las aprobaciones y el ahorro de contexto están en [`../../_shared/WORKFLOW.md`](../../_shared/WORKFLOW.md): **léelo primero**. Aquí va solo lo propio de `agency-video-suite`. Equivalente a `minecraft-video-suite/docs/WORKFLOW.md`.

**Referencias de calidad:**
- Patrones ejecutables: [`../references/agency-animation-patterns.md`](../references/agency-animation-patterns.md)
- Librería aprobada: [`PIEZAS.md`](PIEZAS.md)
- Piso Anti-Slop: [`../../_shared/IMPECCABLE-VIDEO-FLOOR.md`](../../_shared/IMPECCABLE-VIDEO-FLOOR.md)

---

## Elección de motor (HyperFrames · EffectCraft · FilmCraft · Híbrido)

Los tres motores son **de primera clase** en `agency-video-suite` (más **FigCraft** para diseño estático/miniaturas). Decide en `brief.md` y `boards/storyboard.md` qué herramienta lleva cada plano — **cero Higgsfield**:

| Motor | Cuándo manda | Entregable / integración |
| :-- | :-- | :-- |
| **HyperFrames (`motion-kit` v4 + `catalog`)** | UI motion programático a **`60 fps`**, demos HTML de producto, mapas reales, auditorías de landings, tipografía cinética y gráficas de datos | `motion/` → `exports/borrador-<ep>.mp4` o clips limpios hacia FilmCraft |
| **EffectCraft (`effectcraft` MCP / `.ectemplate`)** | Planos *hero* con motion blur óptico, cámara 3D, iluminación/reflejos físicos, zooms cinematográficos de pantalla, compositing avanzado o piezas completas en timeline de motion | `edit/<ep>.ecproj` o `.ectemplate` → MP4 / ProRes / PNG alfa hacia FilmCraft o HyperFrames |
| **FilmCraft (`filmcraft` MCP + `montaje.py`)** | **Timeline editable** para voz grabada, talking-head, B-roll (`broll.json`), ensamblaje híbrido (HyperFrames + EffectCraft + capturas), capas sueltas de SFX y subtítulos (`assets/subtitulos.json`) | `edit/<ep>.fcproj` → `tools/export-timeline.ps1` (solo al pedir exportar) |

---

## Etapas en Agency Video Suite

| Etapa común | En esta suite (HyperFrames · EffectCraft · FilmCraft) |
| :-- | :-- |
| 1. Setup y fuentes | `tools/new-episode.ps1 -Name <ep> -Duration <s_totales>`. Leer `PIEZAS.md`, `references/INDEX.json` (para elegir referentes reales por categoría/slug), `agency-animation-patterns.md` y revisar licencias (`sources.txt`) y coordenadas reales de todo asset del cliente antes de diseñar. En v2/rediseños, llenar **Base medida vs. Meta** en `brief.md`. |
| 2. Historia | Método SCRIPT (`script-brief` → `script-hooks` → `script-structure` → `script-retention` → `script-proof` con `humanizer` + `facts.md`) y `boards/storyboard.md` indicando el **nivel visual (1, 2 o 3)**, el **motor por plano** (HyperFrames / EffectCraft / captura), los **IDs de patrón (`M*`, `U*`, `C*`)**, el **trabajo de cada visual** (*One Job Rule*) y el **objeto firma**. |
| 2b. Boceto animado | Las escenas con cajas grises, el texto real y los tiempos reales, sin acabado: `tools/render-episode.ps1 -Name <ep> -Quality draft -SkipCues`, guardado como `exports/boceto-v1.mp4`. El Estándar v3 no se le exige: solo se juzgan historia y ritmo. |
| 3. Lámina | Un cuadro clave por beat renderizado desde la herramienta real (HyperFrames, EffectCraft o FigCraft → `boards/lamina.jpg`) — **aprobación obligatoria** antes de animar todo. |
| 4. Borrador | HyperFrames: `tools/render-episode.ps1 -Name <ep> -Quality draft -SkipCues -Fps 60 -Width <W> -Height <H>` → `exports/borrador-<ep>.mp4` (mudo). EffectCraft/FilmCraft: render ligero del tramo/comp. En iteraciones, **preview solo del tramo tocado** (`3–5 s`). Correr `python ..\_shared\tools\tempo.py exports\borrador-<ep>.mp4 --tail 1.2` y revisar contra **Estándar v3** + **Drop-off check**. |
| 5–7. Sonido y montaje | **Solo HyperFrames sin voz:** escribir `motion/cues.json` tras aprobar el borrador (`sfx-find.mjs --free`, sin lechos en bucle). **Con voz, talking-head, B-roll, EffectCraft o pedido de timeline editable:** `voice-clean.py` + `montaje.py` en **FilmCraft** (`tools/open-suite.ps1 -Only FilmCraft`, capas sueltas de sonido y `assets/subtitulos.json` obligatorio). |
| 8–9. Ajustes y QA | En HyperFrames: `node ..\_shared\tools\hf-check.mjs episodes\<ep>\motion` sin errores críticos. En todos los motores: verificar `freezedetect`, `blackdetect`, **estancamiento visual > 3 s**, zona segura inferior `20 %` en 9:16, cola `≤ 0.5 s` y lectura móvil. |
| 10. Export | Solo cuando el usuario pida exportar: `tools/render-episode.ps1 -Name <ep> -Quality delivery -Fps 60 -Width <W> -Height <H>` (HyperFrames) o `tools/export-timeline.ps1 -EpisodeDir episodes\<ep>` (FilmCraft) → master `-14 LUFS / ≤ -1.5 dBTP` + `qa/report.json` + auditoría ciega `video-jury`. |

---

## Reglas de oficio (lo que evita salidas planas)

**Formato y FPS**
- **UI motion puro / lanzamientos SaaS:** **`60 fps`** por defecto (alineado con `analysis.csv` de `@bezier_lab`, `@eth.motion` e `@itswylvo`). Solo usar `30` o `24 fps` si el video se apoya en metraje *live-action*/talking-head nativo a esa cadencia.
- **Horizontal `16:9` (`1920×1080`) o vertical `9:16` (`1080×1920`):** se diseña **nativamente** para su lienzo (`data-width`, `data-height` y `viewport` en `index.html` y cada composición). Nunca estirar ni encajar un vertical como si fuera horizontal.

**Profundidad y movimiento (Estándar v3)**
- **Prohibidas las escenas de solo rectángulos planos sobre fondo liso:** toda composición usa `.am-stage` (luz radial direccional + grano sutil `.am-grain`) y profundidad real por capas (`.am-device` con `perspective: 1800px`, `.am-card` con borde interno + sombra de contacto, fotos/mapas propios o render 3D de nivel 3).
- **Continuidad sobre cortes secos:** en beats de UI motion, buscar **`0–3` cortes duros por cada `20 s`**. Usar `AM.arcTravel`, `AM.cameraWhip`, `AM.matchCut` y `AM.morphPill` en lugar de `opacity: 0 → corte`.
- **Interacción real:** todo toque o clic usa `.am-cursor` + `AM.cursorArc` (trayectoria curva, presión `0.86`, onda y reacción del botón). Prohibidos círculos blancos planos haciendo de dedo.
- **Cero congelados y Drop-off Check medido (`tempo.py`):** ningún hold > `0.8 s` completamente quieto (`freezedetect`). Pasar siempre `python ..\_shared\tools\tempo.py <video.mp4> --tail 1.2`: si la mediana de área cambiante cae por debajo de ~`6–8 %` o más del `25 %` del cuerpo queda en `< 1 %`, el video se siente lento aunque `freezedetect` dé `0` (referencia: `@itswylvo` mide `17–23 %` de mediana y `< 1 %` en `~1 %`; `candela-promo-v2` dio `2.4 %` y `45.4 %`). Además: **cero texto clave en el `20 %` inferior** en `9:16` y **cola muerta ≤ `0.5 s`**.
- **Reglas cinematográficas (`cinetic` — ver `agency-animation-patterns.md` §5):** aplicar el **test de desnudez** (ocultar titular y cursor; nunca repetir 3–4 beats seguidos con el mismo split izq/der), **un solo lugar de lectura** (nunca cruzar dos titulares con blur encima), **relojes separados**, **cambios de escala reales** y **música/beat antes de cerrar imagen** en *launch films*.
- **1 movimiento protagonista por golpe + reglas antes que efectos:** evita disparar cámara, pill, toast y texto compitiendo en el mismo segundo. Si un borrador se ve plano o sobrecargado, añade restricciones y corrige encuadre/ritmo; nunca apiles efectos decorativos.
- **Primero catálogo y piezas antes de escribir desde cero:** antes de codificar un componente UI, dispositivo, gráfica o transición nueva, consulta [`PIEZAS.md`](PIEZAS.md) (incluye `motion-kit` v4, catálogo local de HyperFrames `catalog` con `452` moves, plantillas `.ectemplate` de EffectCraft y librerías MIT locales).
- **Nivel 3 (*hero* / compositing avanzado):** cuando el brief exige cámara 3D real, motion blur físico, iluminación compleja o compositing de pantalla de alto acabado, pásalo a **EffectCraft** (MCP `9877` / `.ectemplate`) — y reserva Blender solo si un proyecto comercial exige un modelo 3D físico fuera del alcance de EffectCraft o `vfx-iphone-device`. **No intentes simular 3D físico con `div` planos.**
- **Prueba visual de `5 s` en estilos nuevos y preview parcial en ajustes:** antes de animar 20–45 s de un estilo nuevo, renderiza ~`5 s` reales; al corregir un tramo en borrador, muestra primero solo el tramo tocado.

**Identidad y honestidad**
- **Un solo lugar para tokens:** colores, fuentes y radios viven en `.k { ... }` de `episodes/<ep>/motion/assets/kit.css`. Las escenas usan `var(--k-*)`.
- **Respetar invariantes del cliente/producto:** nunca inventar descargas, badges de tiendas, ratings, clientes ni métricas. Cifras de prueba siempre rotuladas (`DEMO · ...`).
- **Auditar licencias y geografía antes del storyboard:** revisar `sources.txt` de fotos y coordenadas reales de mapas (no asumir que un asset viejo en el repo tiene licencia o ubicación correcta).

---

## Comandos

Desde `agency-video-suite/`:

```powershell
# 1. Crear episodio (copia kit.css, kit.js, motion-kit.css, motion-kit.js y fuentes OFL)
powershell -ExecutionPolicy Bypass -File tools\new-episode.ps1 -Name ep01-slug -Duration 20

# 2. Actualizar kit + motion-kit en un episodio existente
powershell -ExecutionPolicy Bypass -File tools\new-episode.ps1 -Name ep01-slug -SyncKit

# 3. Buscar SFX libres (CC0 / generated)
node ..\_shared\tools\sfx-find.mjs click --free --max-dur 0.6

# 4. Inyectar cues y validar HTML/GSAP/zonas seguras
node ..\_shared\tools\sfx-cues.mjs episodes\ep01-slug\motion
node ..\_shared\tools\hf-check.mjs episodes\ep01-slug\motion

# 5. Borrador rápido mudo 16:9 @ 60 fps + chequeo de actividad visual (tempo.py)
powershell -ExecutionPolicy Bypass -File tools\render-episode.ps1 -Name ep01-slug -Quality draft -SkipCues -Fps 60 -Width 1920 -Height 1080
python ..\_shared\tools\tempo.py episodes\ep01-slug\exports\borrador-ep01-slug.mp4 --tail 1.2

# 6. Export final HyperFrames (solo cuando el usuario lo pida)
powershell -ExecutionPolicy Bypass -File tools\render-episode.ps1 -Name ep01-slug -Quality delivery -Fps 60 -Width 1920 -Height 1080

# 7. Buscar bloques/componentes ya hechos en el catálogo local de HyperFrames (query en inglés)
node ..\_shared\skills\hyperframes\scripts\plugin-cli.mjs catalog --query "before after device" --json

# 8. Abrir ArtCraft en vivo con control MCP (EffectCraft 9877, FilmCraft 9878, FigCraft 9879)
powershell -ExecutionPolicy Bypass -File tools\open-suite.ps1

# 9. Montaje editable en FilmCraft y export final desde timeline (cuando haya voz, B-roll o híbrido)
python ..\_shared\tools\montaje.py episodes\ep01-slug
powershell -ExecutionPolicy Bypass -File tools\export-timeline.ps1 -EpisodeDir episodes\ep01-slug
```

---

## Histórico de errores resueltos

El registro de incidencias anteriores (`test-01`, `candela-promo`) vive aparte en [POSTMORTEMS.md](POSTMORTEMS.md) para no inflar el contexto de cada bloque. Cuando una corrección pueda repetirse en cualquier cliente de la suite, añade la regla aquí y el caso en `POSTMORTEMS.md` (o en `_shared/workflow/` si aplica a todos los canales).
