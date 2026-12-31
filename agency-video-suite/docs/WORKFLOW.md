# Flujo de producción de Agency Video Suite (Webs & SaaS)

Las etapas, las aprobaciones y el ahorro de contexto están en [`../../_shared/WORKFLOW.md`](../../_shared/WORKFLOW.md): **léelo primero**. Aquí va solo lo propio de `agency-video-suite`. Equivalente a `minecraft-video-suite/docs/WORKFLOW.md`.

**Referencias de calidad:**
- Patrones ejecutables: [`../references/agency-animation-patterns.md`](../references/agency-animation-patterns.md)
- Librería aprobada: [`PIEZAS.md`](PIEZAS.md)
- Piso Anti-Slop: [`../../_shared/IMPECCABLE-VIDEO-FLOOR.md`](../../_shared/IMPECCABLE-VIDEO-FLOOR.md)

---

## Se dirige por planos, no por guion

El flujo es el mismo que en Minecraft, pero un video de motion graphics no parte de una historia, sino de **qué planos y qué animación se buscan** *(decisión del usuario, 2026-12-31)*. El método SCRIPT solo entra cuando el video lleva voz o guion hablado. El texto en pantalla y las cifras pasan siempre por `humanizer` + `facts.md`.

**Dirección** (en `brief.md`, antes de pensar ningún plano):
- **Tono:** `sobrio` (empresarial, puro), `expresivo` (psicodélico, poco empresarial) o `demo pura` (lo que hace la aplicación, sin adorno). En los tres valen los *bans* del piso Anti-Slop; en `expresivo`, el color y la textura los marcan las fichas.
- **2 o 3 fichas de referencia** de `references/**/*_planos.md`. Un estilo sin ficha se documenta antes, plano por plano.
- **Lo que no se puede perder:** la información y los momentos que tienen que salir.

**Lista de planos** (en `boards/storyboard.md`), una fila por plano:

| # | Segundos | Qué muestra | Tipo de plano | Animación | Ficha y plano | Herramienta |
| :- | :-- | :-- | :-- | :-- | :-- | :-- |

---

## Etapas en Agency Video Suite

Las aprobaciones son las del flujo común. El bloque `1 Historia` de sus sesiones es aquí `1 Dirección`.

| Etapa aquí | Etapa común | Qué se hace y qué se entrega |
| :-- | :-- | :-- |
| 1. Dirección | 1 y 2 | `tools/new-episode.ps1 -Name <ep> -Duration <s_totales>`. Leer `PIEZAS.md`, `references/INDEX.json`, `agency-animation-patterns.md` y las fichas. Revisar licencias (`sources.txt`) y coordenadas reales de todo material del cliente. Llenar tono, fichas y lo que no se puede perder. En v2 o rediseños, además, **Base medida vs. Meta**. |
| 2. Lista de planos | 2 | `boards/storyboard.md` con la tabla de arriba, los **IDs de patrón (`M*`, `U*`, `C*`)**, el **trabajo de cada visual** (*One Job Rule*) y el **objeto firma**. Con voz: `script.md` por SCRIPT (`script-brief` → `script-hooks` → `script-structure` → `script-retention` → `script-proof`). |
| 3. Boceto animado | 2b | El video entero con formas simples, el texto real, las cámaras y los tiempos reales → `exports/boceto-v1.mp4` (`tools/render-episode.ps1 -Name <ep> -Quality draft -SkipCues`). El Estándar v3 no se le exige: solo se juzgan planos y ritmo. |
| 4. Lámina | 3 | `boards/lamina.jpg`: un cuadro clave por plano, con el acabado final y renderizado desde la herramienta que llevará ese plano. |
| 5. Animación por secuencias | 4 | `exports/borrador-<ep>.mp4`, mudo, a `60 fps`. Al corregir, preview solo del tramo tocado (`3–5 s`). Una sola lista de cambios por versión. |
| 6. Montaje en FilmCraft | 5 | Borrador aprobado y limpio en `edit/<ep>.fcproj` (`montaje.py`), con **cada plano en su clip**. `montaje.py` pone el render como un solo clip: se corta en los tiempos de la lista de planos. El usuario ajusta, guarda y avisa. |
| 7. Sonido, voz y subtítulos | 6 a 8 | Capas en clips sueltos (`sfx_mix.py` + `montaje.py`). La voz, si hay, va la última (`voice-clean.py`), con `assets/subtitulos.json`. `motion/cues.json` queda para una pieza que el usuario pida sin timeline. |
| 8. Render final y export | 9 y 10 | El render definitivo sustituye al borrador con el mismo nombre. Exportar solo cuando el usuario lo pida: `tools/export-timeline.ps1 -EpisodeDir episodes\<ep>` → `-14 LUFS / ≤ -1.5 dBTP`, `qa/report.json` y auditoría ciega `video-jury`. |

**Antes de enseñar un borrador:**
- Cada plano puesto al lado de su ficha, y «lo que no se puede perder» repasado punto por punto.
- `node ..\_shared\tools\hf-check.mjs episodes\<ep>\motion` sin errores críticos (planos HyperFrames).
- `python ..\_shared\tools\tempo.py exports\borrador-<ep>.mp4 --tail 1.2`, contra el **Estándar v3** y el *Drop-off check*.
- Sin congelados (`freezedetect`), negros (`blackdetect`) ni **estancamiento visual > 3 s**; zona segura inferior del `20 %` en 9:16; cola `≤ 0.5 s`; lectura en móvil.

---

## Qué herramienta lleva cada plano

Se decide en la lista de planos. **Cero Higgsfield.**

| El plano necesita | Herramienta | Entrega |
| :-- | :-- | :-- |
| Mapa que aparece y se abre, interfaz real, demos HTML, datos, texto exacto, tipografía cinética | **HyperFrames** (`motion-kit` v4 + `catalog`) | `motion/` → MP4 a `60 fps`, o capa suelta para EffectCraft |
| Transiciones, cartas, elementos que viajan en curva, cámara 3D, luz, *motion blur* y composición final | **EffectCraft** (`effectcraft` MCP / `.ectemplate`) | `edit/<ep>.ecproj` → MP4, ProRes o PNG alfa |
| Un objeto 3D de verdad (teléfono, producto con volumen) | **Blender** (`blender` MCP; se abre aparte y se conecta en *View3D > Sidebar > MCP for Blender*) | Render del plano con alfa, para componer en EffectCraft |
| Cortes, orden, ritmo, sonido, voz y subtítulos | **FilmCraft** (`filmcraft` MCP + `montaje.py`) | `edit/<ep>.fcproj` |
| Diseño estático y miniaturas | **FigCraft** (`figcraft` MCP) | Imagen |

HyperFrames se usa siempre que resuelva bien el plano, pero el acabado no se queda ahí: un plano protagonista se compone en EffectCraft.

**Sin probar todavía:** agency no tiene ningún plano hecho en EffectCraft ni en Blender, ni ha pasado una capa de HyperFrames con transparencia a EffectCraft. El primer episodio que lo necesite lo prueba con un solo plano antes de dar por buena la lista.

**Lo que ajusta el usuario:** en FilmCraft, cortar, mover, alargar o quitar un plano y el sonido, y sus cortes mandan. Lo que pasa dentro de un plano (movimiento, cámara, color, texto) se pide con palabras, con plano y segundo.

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
- **Nivel 3 (*hero* / compositing avanzado):** cámara 3D, *motion blur* físico, iluminación o composición de pantalla van en **EffectCraft** (MCP `9877` / `.ectemplate`); un objeto 3D de verdad va en **Blender**. **No intentes simular 3D físico con `div` planos.**
- **Prueba visual de `5 s` en estilos nuevos y preview parcial en ajustes:** antes de animar 20–45 s de un estilo nuevo, renderiza ~`5 s` reales; al corregir un tramo en borrador, muestra primero solo el tramo tocado.

**Identidad y honestidad**
- **Un solo lugar para tokens:** colores, fuentes y radios viven en `.k { ... }` de `episodes/<ep>/motion/assets/kit.css`. Las escenas usan `var(--k-*)`.
- **Respetar invariantes del cliente/producto:** nunca inventar descargas, badges de tiendas, ratings, clientes ni métricas. Cifras de prueba siempre rotuladas (`DEMO · ...`).
- **Auditar licencias y geografía antes del storyboard:** revisar `sources.txt` de fotos y coordenadas reales de mapas (no asumir que un asset viejo en el repo tiene licencia o ubicación correcta).

---

## Reel de fotos recortadas (9:16)

Para una idea que se cuenta con objetos reales y palabras grandes. Técnicas tomadas de [claude-cinematic-reels](https://github.com/ClaudeWorkflows/claude-cinematic-reels) (MIT), sin su motor: se hace en HyperFrames y sigue las etapas de siempre.

**Las 5 reglas, escena por escena:**
1. **Cada línea tiene su escena:** la imagen cambia cuando cambia la idea, y dos escenas no se parecen.
2. **Un color dominante por escena** (`--k-ground` en esa escena), siempre uno de los 3 fijos del reel.
3. **Fotos reales recortadas**, con licencia anotada en `sources.csv`. Sin íconos, emojis, gente de banco de imágenes ni logos ajenos.
4. **Profundidad:** palabra gigante detrás (`.am-huge`), objeto delante, luz que cruza el objeto despacio.
5. **Tiempo:** ninguna palabra aparece antes de decirse y cada objeto aterriza en la palabra que le toca.

**Cómo se arma:**
- Unas 5 líneas de menos de 12 palabras, 20–30 s. La primera hace que la persona se reconozca; la última pide una sola acción.
- Recorte: `python tools\recorte.py episodes\<ep> foto.jpg ...` y revisar `qa/recortes.jpg` antes de maquetar. Los objetos blancos sobre fondo blanco suelen perder borde: cambia de foto.
- Tiempos: en borrador, estimados; con la voz grabada, `..\_shared\tools\transcribe.ps1 -AudioPath <voz> -Language es -Text <guion.txt> -Out <words.json>` y se copian los `start` a la escena (sin `fetch` en render).
- Cada escena: `.am-stage`, capas `.am-layer[data-z]` de atrás hacia delante (`-0.3` la palabra, `0.1` el objeto) y `AM.sceneCamera`, `AM.landOn`, `AM.sayWords`, `AM.cutoutLight` (ver [PIEZAS.md](PIEZAS.md)). En la primera escena la palabra gigante ya está en pantalla en el segundo 0 (sin `sayWords`): ese cuadro es la miniatura. Los avisos `container_overflow` de `.am-layer` son normales: la cámara escala las capas más allá del cuadro.
- Antes de mostrar: nada tapa una palabra que deba leerse, nada toca el borde a menos de 60 px, ninguna pantalla casi vacía más de 0,5 s, ninguna escena quieta más de 2 s.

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

# 4. Validar HTML/GSAP/zonas seguras (los cues solo si la pieza va sin timeline)
node ..\_shared\tools\sfx-cues.mjs episodes\ep01-slug\motion
node ..\_shared\tools\hf-check.mjs episodes\ep01-slug\motion

# 5. Borrador rápido mudo 16:9 @ 60 fps + chequeo de actividad visual (tempo.py)
powershell -ExecutionPolicy Bypass -File tools\render-episode.ps1 -Name ep01-slug -Quality draft -SkipCues -Fps 60 -Width 1920 -Height 1080
python ..\_shared\tools\tempo.py episodes\ep01-slug\exports\borrador-ep01-slug.mp4 --tail 1.2

# 6. Export final de una pieza sin timeline (solo cuando el usuario lo pida)
powershell -ExecutionPolicy Bypass -File tools\render-episode.ps1 -Name ep01-slug -Quality delivery -Fps 60 -Width 1920 -Height 1080

# 7. Buscar bloques/componentes ya hechos en el catálogo local de HyperFrames (query en inglés)
node ..\_shared\skills\hyperframes\scripts\plugin-cli.mjs catalog --query "before after device" --json

# 8. Abrir ArtCraft en vivo con control MCP (EffectCraft 9877, FilmCraft 9878, FigCraft 9879)
powershell -ExecutionPolicy Bypass -File tools\open-suite.ps1

# 9. Montaje editable en FilmCraft y export final desde el timeline
python ..\_shared\tools\montaje.py episodes\ep01-slug
powershell -ExecutionPolicy Bypass -File tools\export-timeline.ps1 -EpisodeDir episodes\ep01-slug
```

---

## Histórico de errores resueltos

El registro de incidencias anteriores (`test-01`, `candela-promo`) vive aparte en [POSTMORTEMS.md](POSTMORTEMS.md) para no inflar el contexto de cada bloque. Cuando una corrección pueda repetirse en cualquier cliente de la suite, añade la regla aquí y el caso en `POSTMORTEMS.md` (o en `_shared/workflow/` si aplica a todos los canales).
