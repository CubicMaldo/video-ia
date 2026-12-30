# Flujo común de producción

**Así se trabaja cualquier video de cualquier canal** *(decisión del usuario, 2026-12-21)*. El `docs/WORKFLOW.md` de cada suite añade lo propio de su nicho y gana en lo suyo; el `prompt.md` de un episodio gana sobre los dos.

> **Arquitectura modular (ahorro de contexto):** este archivo es el mapa corto obligatorio. Cada bloque lee **solo** su módulo en `_shared/workflow/`:
> - [historia-y-storyboard.md](workflow/historia-y-storyboard.md) — bloques 1, 2 y 3 (boceto animado, una lista por versión, historia, lámina, borrador, Estándar v3)
> - [sonido-y-montaje.md](workflow/sonido-y-montaje.md) — bloques 4 y 5 (voz, timeline editable, sonido, subtítulos, Colab y entrega)
> - [publicacion.md](workflow/publicacion.md) — sesión principal, etapas 11–12 (master multiplataforma, YouTube/TikTok/Reels, Ask Studio y métricas)
> - [ahorro-contexto.md](workflow/ahorro-contexto.md) — disciplina de tokens, sesiones y automatización
> - [postmortems.md](workflow/postmortems.md) — histórico de «Errores que ya pasaron» *(solo consulta/auditoría, no lectura de rutina)*

## Cómo pedir un episodio

```text
Episodio <nombre>, siguiendo el WORKFLOW.
Concepto: <la idea y lo que ya está decidido>.
Lo demás lo inventas tú.
```

## Etapas

Una etapa a la vez. Donde dice **Sí**, entrega el resultado y para hasta que el usuario apruebe. «Apruebo, sigue» vale para la etapa siguiente, no para todas. Cada aprobación se marca con fecha en `brief.md`.

| # | Etapa | Entrega | ¿Espera aprobación? |
| :- | :-- | :-- | :-- |
| 1 | Leer `prompt.md`, referencias (**≥ 3 videos por estilo nuevo**, medidos cuadro a cuadro en `references/<nicho>-animation-patterns.md` y descompuestos en concepto/objetivo/progresión/incertidumbre/payoff; inspeccionar minutos con visuales usando `video-ref-review`), `docs/PIEZAS.md` y skills del nicho. **Auditar licencias (`sources.txt`), permisos y datos/coordenadas reales** de todo asset antes de diseñar. Si toca elegir idea, revisar outliers reales (`_shared/tools/trend-scout.py`, priorizando breakouts de canales pequeños) y descartar las primeras 10 ideas obvias. Copiar `episodes/_template` | Carpeta del episodio | No |
| 2 | Brief con método SCRIPT (`script-brief`): **test de 1 oración**, ***stakes*/progresión**, **1 único experimento** heredado del tracker anterior y **packaging antes de guionizar/producir** (título + concepto de miniatura en largo o frame `0–1 s` sin sonido en Short). Guion con `humanizer` (**premisa ≤ 5 s** en Short / **`0–30 s` sin setup obvio** en largo), hechos en `facts.md`, voz guía sin respiraciones y storyboard **escrito** (nivel visual 1/2/3 e IDs de `PIEZAS.md`). Opcional: crítica ciega con segundo modelo fresco | `brief.md`, `script.md`, `edit/voice.wav`, `boards/storyboard.md` | **Sí**: idea, packaging e historia. |
| 2b | **Boceto animado:** video entero con poses simples y sus tiempos sobre la voz guía ([historia-y-storyboard.md](workflow/historia-y-storyboard.md)) | `exports/boceto-v*.mp4` | **Sí**: historia en movimiento, recorridos y ritmo. Preguntar si lámina real o generada |
| 3 | Lámina con un cuadro por momento clave | `boards/lamina.jpg` | **Sí** |
| 4 | Video completo en borrador ligero | `exports/borrador-*.mp4` | **Sí**, con una sola lista de cambios por versión |
| 5 | Borrador aprobado, **limpio** (sin voz, sonidos ni rótulos pegados), en el timeline con los rótulos (`montaje.py`) | `exports/<ep>-limpio.mp4` provisional y `edit/<ep>.fcproj` en FilmCraft | **Sí**: el usuario corta/ajusta ritmo si quiere, guarda y avisa |
| 6 | Sonidos propios de lo que se ve, una capa completa, cada sonido como clip suelto | Pistas nuevas en el mismo proyecto | No, sigue con la 7 |
| 7 | Sonidos externos y música, otra capa, también en clips sueltos | Pistas nuevas en el mismo proyecto | **Sí**: las dos capas juntas |
| 7b | Voz (último del bloque de sonido): repasar guion contra borrador aprobado, generar frases y montarlas en su acción | `edit/voice.wav` y pista Voz; sonidos bajan donde se habla | **Sí** |
| 8 | Subtítulos, uno por clip, y repaso del conjunto | Proyecto abierto y guardado | **Sí**: se revisa en el timeline |
| 9 | Render final (con Blender corre en Colab en paralelo a 5–8). Sustituye al borrador con el mismo nombre | `exports/<ep>-limpio.mp4` definitivo visto en timeline | **Sí** |
| 10 | Exportar con `export-timeline.ps1` (o `render-episode.ps1` en HyperFrames) y `video-jury` | `exports/<ep>_youtube.mp4` | Solo cuando el usuario pide exportar |
| 11 | Textos de publicación con `humanizer` ([publicacion.md](workflow/publicacion.md)): refinar título y portada (`3:4`/`9:16`), 2 alternativas, descripción, etiquetas, notificación, audiencia y divulgación IA | En el chat, listos para copiar | Publica el usuario |
| 12 | Documentar cierre con `close-episode.ps1`: peticiones/cambios en `brief.md`, piezas nuevas en `PIEZAS.md`, tracker y `token-report.py` | `brief.md`, tracker y catálogo | No |

Una etapa que no aplica (video sin voz, sin animación o sin capa externa) se salta y se dice.

## Sesiones: una principal y una subsesión por bloque

Decisión del usuario *(2026-12-21 / 2026-12-24 / 2026-12-25)*. El episodio se pide en una sesión nueva (**principal**); cada bloque se trabaja en una **subsesión** limpia, sin worktree.

| Sesión | Etapas | Modelo (Claude Code · Antigravity) | Termina cuando |
| :-- | :-- | :-- | :-- |
| **Principal**: `<ep>` | 1, 11 y 12, y abrir cada bloque | **Sonnet · Helium** | Publicado y documentado |
| `<ep> · 1 Historia` | 2 | **Opus · Neon** | Historia aprobada |
| `<ep> · 2 Storyboard` | 2b y 3 | **Opus · Neon** | Boceto y lámina aprobados, y una ficha y un archivo por secuencia |
| `<ep> · 3A Animación <secuencia>`, `3B`… | 4, solo sus planos | **Sonnet · Helium**, sin subagentes *(Opus solo si falla 1 intento complejo)* | Sus planos animados y sin avisos por mirar |
| `<ep> · 3 Unión` | 4, video completo | **Opus · Neon** *(o Sonnet si solo empalma sin rediseño)*, sin subagentes | Borrador entregado y lista de cambios recibida, o borrador aprobado |
| `<ep> · 3 Cambios vN` | 4, una lista de cambios | **Sonnet · Helium**, sin subagentes | Versión entregada; la aprobada sigue con lámina final y Colab |
| `<ep> · 3 Render` | vigilar `colab` en paralelo | **Sonnet · Helium** *(o Haiku para conteo/polling)* | Render final descargado y verificado |
| `<ep> · 4 Sonido` | 5, 6, 7 y 7b, en ese orden, sobre borrador | **Sonnet · Helium** | Sonidos y voz aprobados |
| `<ep> · 5 Montaje y render` | 8, 9 y 10 | **Sonnet · Helium**, sin subagentes | Exportado |

- **Paridad Claude Code y Antigravity:** solo la principal abre un bloque a la vez, con contexto limpio y **sin worktree** (voz, renders y `.blend`/`.fcproj` no están en git).
  - **Claude Code:** `start_session` (`initiation: "user_asked"`, `context: "fresh"`, `use_worktree: false`). Una subsesión no abre otras.
  - **Antigravity:** `invoke_subagent` con `TypeName: "self"` y `Workspace: "inherit"`, o conversación nueva «Continúa `<ep>`, bloque N» cuando haya varios turnos interactivos de aprobación.
  - **Regla de workspace:** abrir la carpeta de la suite (`agency-video-suite/`, `minecraft-video-suite/`) como workspace para cargar sus `.agents/`, `.mcp.json`, `AGENTS.md` y `CLAUDE.md`.
- **Misma carpeta, sin worktree:** trabaja **una subsesión a la vez** (única excepción: Colab en segundo plano, lanzado y vigilado por una sesión corta `<ep> · 3 Render`, mientras `4 Sonido` edita).
- **Modelo fijo dentro del bloque:** se elige al abrir y no se cambia a mitad (evita reescribir caché). Si en Montaje surge un cambio creativo, se devuelve a su bloque.
- **Animación por secuencias** *(decisión del usuario, 2026-12-26)*: una secuencia son 3 a 5 planos seguidos que comparten lugar; un Short de 30 s suele tener 2 y uno de 100 s, 3 o 4. Un video de una sola secuencia se anima en una sesión, `<ep> · 3 Animación`, que también entrega el borrador.
  - **Traspaso de Storyboard:** al aprobar la lámina deja la escena construida, un archivo por secuencia, lo compartido en `comun.py` y las piezas nuevas en la librería. En `brief.md`, sección «Para animar», una ficha de ≤ 10 líneas por secuencia: planos y cuadros, qué pasa, cómo empieza y cómo termina cada personaje, y piezas que usa.
  - **Una tras otra:** comparten carpeta. De `3A` a `3 Unión` no hay aprobación del usuario: la principal abre la siguiente cuando la anterior termina.
  - **Unión:** revisa los cortes entre secuencias, entrega el borrador entero y pide una sola lista de cambios. No aplica la lista: la deja en `brief.md` ordenada por secuencia y termina. Si el borrador se aprueba sin cambios, sigue ella con lámina final y Colab.
  - **Cambios vN:** una sesión nueva por lista. Lee solo las secuencias que la lista toca.
- **Pasar al bloque siguiente:** el usuario dice «sigue» en la principal; ella comprueba `brief.md` y archivos entregados (sin releer todo) y abre el siguiente. Si un bloque se compacta con cambios abiertos, pedir `<ep> · Nb Ajustes`; en animación, terminar el plano en curso, anotar en su ficha lo que falta y seguir en una sesión nueva de la misma secuencia. Al publicar, ofrecer archivar subsesiones (no archivar sin permiso).

## Disciplina común de ejecución (Claude Code y Antigravity)

- **Ejecuta directo y verifica antes de reportar:** sin narrar planes largos ni entregar cambios sin correr su comprobación real (`hf-check.mjs`, `check_scene.py`, `qa-export.ps1` o prueba del kit).
- **Cierre corto y transparente por entrega:** (1) veredicto y cifras medidas, (2) decisiones tomadas sin preguntar y reglas dobladas (si hubo), y (3) máximo **3** puntos pendientes o «Listo para aprobar».
- **En iteraciones (v2 / rediseños / A/B):** abre `brief.md` con tabla **Base medida vs. Meta** (FPS, cortes duros, congelado más largo, negros, LUFS, `tempo.py`) antes de editar escenas.
- **Reglas antes que efectos:** corrige planos flojos quitando capas, ruido o movimiento simultáneo; nunca apilando efectos decorativos.
- **Preview solo del tramo tocado:** renderiza primero los `3–5 s` o planos afectados antes de re-renderizar todo el episodio.
- **El PC no se duerme:** `mc_shots.py` y `colab-render.ps1` impiden suspensión; en trabajos largos, pedir `request_keep_awake` (Claude Code) o avisar al usuario (Antigravity) y recordar que cerrar la tapa suspende igual.
- **Fortaleza real de cada agente:** Antigravity (Gemini) revisa movimiento directo del `.mp4` citando el segundo exacto; Claude Code audita `contact-sheet.jpg` y cuadros clave; **ambos** miden audio/técnica por `qa-export.ps1` (`report.json`).

## Según el motor

| Motor | Borrador | Sonido y montaje |
| :-- | :-- | :-- |
| **HyperFrames** | `render-episode.ps1 -Quality draft -SkipCues` | `motion/cues.json`. Con voz grabada, B-roll o pedido de timeline: exportar limpio y montar en **FilmCraft** (`montaje.py`) |
| **EffectCraft (GUI / MCP)** | Render ligero de comp o tramo afectado (MP4 o ProRes/PNG alfa) | Export limpio hacia **FilmCraft** (`montaje.py` + `sfx_mix.py`) o composición con HyperFrames |
| **Blender, cámara o captura** | Render ligero o corte rápido (`mc_shots.py` en Minecraft) | `_shared/tools/sfx_mix.py` (un archivo por sonido) + `_shared/tools/montaje.py` en **FilmCraft** |

## Qué lee cada bloque

Lo creativo se lee entero; el código se consulta por partes (lista de funciones primero, **prohibido `cat` de múltiples archivos o salidas > 20 KB**). Las imágenes de revisión se leen como **JPEG `q=82`, máx. `1280 px`** (recorte `.png` solo para defectos finos); tandas de > 6–8 imágenes o revisión de MP4 van en Antigravity. **No leas módulos de otros bloques ni `POSTMORTEMS.md` durante producción.**

| Bloque | Entero | Solo la parte que toque |
| :-- | :-- | :-- |
| **Principal** (1, 11–12) | `prompt.md`, este `WORKFLOW.md`, [publicacion.md](workflow/publicacion.md), [ahorro-contexto.md](workflow/ahorro-contexto.md), `docs/WORKFLOW.md` | `brief.md` (verificar entregas); `retention-tracker.csv` |
| **1 Historia** | `prompt.md`, este `WORKFLOW.md`, [historia-y-storyboard.md](workflow/historia-y-storyboard.md), `docs/WORKFLOW.md`, skills SCRIPT + `storyboard`, referencias de estilo | `docs/PIEZAS.md`; guion del episodio modelo |
| **2 Storyboard** | `brief.md`, `boards/storyboard.md`, [historia-y-storyboard.md](workflow/historia-y-storyboard.md), `docs/WORKFLOW.md`, `IMPECCABLE-VIDEO-FLOOR.md`, skills `storyboard` + motor, referencias de look, `docs/PIEZAS.md` | Librería de la suite; escena del episodio modelo |
| **3 Animación** (cada secuencia y cada Cambios) | Su ficha de «Para animar» o la lista de cambios, el archivo de su secuencia, `comun.py`, sus franjas de `boards/`, [historia-y-storyboard.md](workflow/historia-y-storyboard.md), `docs/WORKFLOW.md`, referencia de cadencia | De la librería, la lista de funciones y después solo la función que vaya a usar; de otra secuencia, solo el plano que toca con la suya. Nunca `mc_shots.py` ni `check_scene.py` enteros |
| **4 Sonido** | `brief.md`, `boards/`, [sonido-y-montaje.md](workflow/sonido-y-montaje.md), `docs/WORKFLOW.md`, `docs/PIEZAS.md`, capas de sonido del modelo | Escena (cuadros de golpe); motor de sonido |
| **5 Montaje y render** | `brief.md`, `edit/montaje.json`, `edit/guion.txt`, [sonido-y-montaje.md](workflow/sonido-y-montaje.md), estilo de subtítulos, `IMPECCABLE-VIDEO-FLOOR.md` | `boards/`; `montaje.py` solo si falla |

Lista compacta de funciones de Minecraft (~5k caracteres vs. ~81k de código):
```powershell
Select-String -Path tools\blender\*.py, tools\mc_sfx.py -Pattern '^(def|class) '
```

Una secuencia de Blender se prueba sola con `SOLO`, únicamente con `construir`: los demás planos quedan vacíos. Para verla, `borrador` normal, que solo dibuja lo que cambió y lo deja en `qa/tira.jpg`.
```powershell
$env:SOLO='3,4'; python tools\mc_shots.py episodes\ep01-slug construir; $env:SOLO=$null
```

## Valores por defecto (`suite.json`)

Voz a `-16 LUFS`, sonidos `5 dB` más bajos mientras hay voz, master a `-14 LUFS` con pico real `≤ -1,5 dBTP` y freezes `< 0,8 s`. FPS, resolución y `runTempo` viven en `<suite>/suite.json` y los leen automáticamente `render-episode.ps1`, `export-timeline.ps1` y `qa-export.ps1`.

## Comandos clave

Desde la carpeta de la suite:

```powershell
# Voz limpia y tiempos por palabra
python ..\_shared\tools\voice-clean.py episodes\ep01-slug\edit\voice.wav
powershell -ExecutionPolicy Bypass -File tools\transcribe.ps1 -AudioPath episodes\ep01-slug\edit\voice.wav -Out episodes\ep01-slug\edit\voice.words.json

# Timeline editable en FilmCraft (repetir por capa; abrir siempre con open-suite.ps1)
python ..\_shared\tools\montaje.py episodes\ep01-slug
powershell -ExecutionPolicy Bypass -File tools\open-suite.ps1 -Only FilmCraft

# Export final (solo cuando el usuario lo pida)
powershell -ExecutionPolicy Bypass -File tools\export-timeline.ps1 -EpisodeDir episodes\ep01-slug

# Revisión de escena Blender (usa paths.ps1 / Blender 4.5 automático) y actividad visual
python ..\_shared\tools\tempo.py episodes\ep01-slug\exports\borrador-ep01-slug.mp4 --tail 1.2

# Cierre de episodio (etapa 12), costos (Claude Code + Antigravity) y salud del monorepo
powershell -ExecutionPolicy Bypass -File ..\_shared\tools\close-episode.ps1 -EpisodeDir episodes\ep01-slug
python ..\_shared\tools\token-report.py ep01-slug
powershell -ExecutionPolicy Bypass -File ..\_shared\tools\sync-suites.ps1 -Check
powershell -ExecutionPolicy Bypass -File ..\_shared\tools\run-tests.ps1
```

Cuando el usuario corrija algo repetible: si vale para cualquier canal va al módulo correspondiente de `_shared/workflow/` (y su historial en [postmortems.md](workflow/postmortems.md)); si es del nicho, al `docs/WORKFLOW.md` de la suite. Si se puede comprobar, también a la herramienta.
