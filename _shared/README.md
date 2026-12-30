# `_shared` — Núcleo Compartido de Video (Skills + Tools)

Fuente única de verdad para **todos** los proyectos/canales de video bajo `C:\Users\Maldonado\Documents\Projects\video-ia\`:
- `minecraft-video-suite\` — Canal *faceless* de Minecraft (Blender + MCPrep + ArtCraft en vivo).
- `agency-video-suite\` — Videos comerciales para vender páginas web y SaaS (HyperFrames + ArtCraft `EffectCraft` / `FilmCraft` / `FigCraft` en vivo, **sin Blender** salvo exigencia 3D explícita).
- *(futuros canales)* — Solo agregan sus 1–2 skills propios, sus referencias y su `.mcp.json` / plugin local.

> **Flujo único y paridad Claude Code / Antigravity (obligatorio en todos los proyectos):** [`WORKFLOW.md`](WORKFLOW.md) — etapas con aprobación, aislamiento de subsesiones por bloque en ambos agentes, disciplina común de ejecución, montaje editable, sonido por capas y errores que ya pasaron. Cada suite añade solo lo de su nicho en `docs/WORKFLOW.md` y enlaza `CLAUDE.md` → `@AGENTS.md`.

> **Piso Anti-Slop único (obligatorio en todos los proyectos):** [`IMPECCABLE-VIDEO-FLOOR.md`](IMPECCABLE-VIDEO-FLOOR.md) — reglas derivadas de `impeccable` (bans, superficie, tipografía, color/contraste, layout/carga cognitiva, motion y triaje de pulido) + reglas transferibles de `awwwards` y `jury` (test de póster, *motion verb*, momento firma, orientación < 3 s y QA ciego basado en evidencia).

## Skills universales (18 skills en `skills/`)

Cada proyecto enlaza estas carpetas mediante **junctions de Windows** dentro de `.agents/skills/` (y `.claude/skills` → `.agents/skills`), sin duplicar ni un archivo:

| Grupo | Skill | Uso |
| :--- | :--- | :--- |
| **Escritura / Pulido** | **`humanizer`** | Reescribe prosa que suena a IA (v5.0.0 completa) protegiendo citas, hechos y voz del autor. |
| **Método SCRIPT** | **`script-method`** | Orquestador S → C → R → I → P → T. |
| **Método SCRIPT** | **`script-brief`** | S: brief, 3 preguntas selectoras de estilo, 5 reglas de consistencia y conteo de palabras. |
| **Método SCRIPT** | **`script-hooks`** | C: 10 hooks (<12 palabras, 6 estilos), top 3 y texto visible sin sonido. |
| **Método SCRIPT** | **`script-structure`** | R: estructura Short/largo adaptada a entretener, enseñar o vender webs/SaaS. |
| **Método SCRIPT** | **`script-retention`** | I: *retention proof* e interrupciones de patrón calibradas por nicho. |
| **Método SCRIPT** | **`script-proof`** | P: polish (`humanizer`) + Fact Check de 3 pasadas + banderas rojas + `facts.md`. |
| **Método SCRIPT** | **`script-track`** | T: métricas, `retention-tracker.csv`, 3 reglas nuevas y `hooks-swipe.md`. |
| **Producción** | **`video-edit-blueprint`** | Esquema de edición (`edit-plan.md`) basado en nicho, audiencia, `references/` del proyecto y 4 pilares de retención (escalable por perfiles en `niche-profiles.md`). |
| **Producción** | **`video-motion-graphics`** | Diseño y animación en **FigCraft** y **EffectCraft** en vivo. |
| **Producción** | **`hyperframes`** | Motion graphics HTML/CSS/JS/GSAP → MP4 (HeyGen, Apache 2.0; útil sobre todo para UI/SaaS/launch videos; requiere Node ≥ 22.19). |
| **Producción** | **`video-pacing-edit`** | Edición, poda, J/L cuts, música y SFX en **FilmCraft** en vivo (-14 LUFS / -1.5 dBTP). |
| **Producción** | **`video-repurpose-clips`** | Convierte un video largo en 3–7 Shorts puntuados (`clips.json`) usando `transcribe.ps1` + `cut-clips.ps1`. |
| **Preproducción** | **`storyboard`** | Storyboard escrito primero y visual real o generado antes de animar. |
| **QA** | **`video-jury`** | Auditoría basada en evidencia con `qa-export.ps1` (`report.json` + `contact-sheet.jpg`). |
| **Referencias** | **`video-ref-review`** | Revisa videos de referencia (YouTube/Reels/MP4) con audio + capturas `720p` de los minutos visuales y detecta brechas del sistema. |
| **Alcance** | **`video-variants`** | Variaciones de edición para Trial Reels y sistema de miniaturas/A-B para YouTube. |

## Herramientas compartidas (`tools/`)

- `qa-export.ps1` — `ffprobe`, loudness `ebur128` (LUFS, True Peak, LRA), `silencedetect`, `blackdetect` y `freezedetect` con tramos en segundos, `verdict` PASS / REVIEW / FAIL (`-Strict` sale con 1 en FAIL; `-ExpectWidth/-ExpectHeight/-ExpectFps/-MinSec/-MaxSec`) y `contact-sheet.jpg` con timestamps.
- `tempo.py` — Mide `%` de área visual cambiando cada `200 ms` (`area`, `center`, `outside`; adaptado de `Leonxlnx/cinetic`, MIT) para detectar **tramos dormidos** (`quiet_runs`) que `freezedetect` no atrapa cuando solo cambia un reloj o deriva mínima, y compara los pasajes más flojos contra el más fuerte.
- `master-audio.ps1` — Normaliza a -14 LUFS con True Peak <= -1,5 dBTP medido **después** de codificar AAC; itera ganancia y techo del limitador hasta cumplir.
- `render-episode.ps1` — Pipeline de un episodio HyperFrames: `sfx-cues` -> `hf-check` -> render -> `master-audio` -> `qa-export -Strict`. Con `-Quality draft` entrega `exports/borrador-<ep>.mp4` sin QA y no toca el export final.
- `hf-check.mjs` — `hyperframes check --json` resumido y ordenado (errores primero); sale con 1 si hay errores.
- `sfx-catalog.mjs` — Analiza toda la biblioteca de SFX (duración, onset, pico, cola a -40 dB, licencia y autor desde `INDEX.csv` / `ATTRIBUTION.csv`) en `assets/sfx/catalog.json` (no versionado; incremental).
- `sfx-find.mjs` — Busca en el catálogo por palabras, duración y licencia (`--free` = CC0 o generado).
- `sfx-cues.mjs` — Convierte `motion/cues.json` en `<audio>` alineados por onset o pico, copia los archivos, avisa de huecos, repeticiones, lechos largos y licencias, y escribe `credits.txt` (atribuciones BY obligatorias).
- `backup-scene.ps1` — Copia con timestamp antes de mutaciones grandes por MCP.
- `voice-clean.py` — Silencia las respiraciones de una toma sin mover los tiempos; se adapta al nivel y al ruido de cada voz (`--check` solo revisa).
- `voice-guide.py` — Genera la voz guía de un episodio.
- `export-timeline.ps1` — Exporta el proyecto de FilmCraft de un episodio para YouTube, con master de audio y QA. Solo cuando el usuario lo pide; nunca reemplaza un export anterior.
- `broll.py` — Busca frases en cualquier `*.words.json` (`find`) y valida/prepara `edit/broll.json` (`prepare [--download]`: archivos, duración, licencia y solapes).
- `montaje.py` — Crea el proyecto de FilmCraft con video limpio, voz y B-roll opcional en `V2` (`"broll": "broll.json"`); al repetirlo añade cada sonido y subtítulo como clip suelto, siguiendo los cortes del usuario. Solo rellena pistas vacías. Estilo por canal en `<suite>/assets/subtitulos.json`. No exporta.
- `sfx_mix.py` — Capas de sonido por cuadro, con un archivo por sonido en `edit/clips/`: `World` (sonidos propios del video) y `External` (biblioteca compartida, solo uso libre).
- `check_scene.py` — Revisa una escena de Blender: objetos que se encogen, extremidades dobladas, cámara a saltos o detenida, personajes que atraviesan el escenario (mallas `set_*`) y *motion blur*.
- `colab-render.ps1` — Renderiza un `.blend` en una GPU de Google Colab; antes pasa `check_scene.py`. Guía en `minecraft-video-suite/docs/COLAB.md`.
- `open-suite.ps1` — Abre FilmCraft, EffectCraft, FigCraft y Blender con control activo (`-Only FilmCraft`). Cada suite lo llama con su propia carpeta.
- `trend-scout.py` — Busca tendencias de YouTube/TikTok/Instagram/Reddit según `trend-scout.config.json` y detecta audios en tendencia (YouTube: long form a 365 días contra los 10 videos anteriores del canal, formatos repetibles, canales pequeños por vistas/suscriptores; todo en `trends/<fecha>-outliers.csv`; los canales descubiertos se guardan en `trends/.cache/`; `--explicar URL` dice en qué paso se cayó un video) (Stage 1 gratis desde el scrape; `--audios` verifica cada sonido en TikTok/Instagram vía Apify).
- `transcribe.ps1` — Tiempos por palabra con `studio-audio` (parakeet por defecto; entorno en `Projects\_archivo\studio-motor-video\workers\audio\.venv`).
- `cut-clips.ps1` — Corta clips desde `clips.json` con `ffmpeg` (`-Vertical` para crop centrado 1080×1920).
- `new-niche.ps1 -Name <slug> -Niche "<descripción>"` — Crea `<slug>-video-suite\` desde `templates/niche/` con los skills, la música y los SFX compartidos enlazados, más los esqueletos `docs/WORKFLOW.md`, `docs/PIEZAS.md` y `references/animation-patterns.md` (estándar v3 desde el día 1); el agente adapta la estructura en el primer arranque.
- **SFX generales compartidos (`assets/sfx/`):** `ui/` (14 WAV CC0 Kenney + licencia), `whooshes/`, `risers/` e `impacts/` (generados con `earshot`), `foley/` (mecánicos y ambiente) y `memes/` (gags). Los del pack KORBANN tienen licencia `unknown` en su `ATTRIBUTION.csv`. Cada suite los enlaza por **junctions de Windows** y mantiene solo sus SFX de nicho (p. ej. `game-cues/` en Minecraft, `brand/` en Agency).
- **SFX CLI (`earshot`):** instalado como `uv tool` (CPU-only, base sin MCP ni `[listen]`) para generar nuevos efectos en `_shared/assets/sfx/` (no usar en Roblox).
