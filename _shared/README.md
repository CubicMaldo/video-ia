# `_shared` — Núcleo Compartido de Video (Skills + Tools)

Fuente única de verdad para **todos** los proyectos/canales de video bajo `C:\Users\Maldonado\Documents\Projects\video-ia\`:
- `minecraft-video-suite\` — Canal *faceless* de Minecraft (Blender + MCPrep + ArtCraft en vivo).
- `agency-video-suite\` — Videos comerciales para vender páginas web y SaaS (ArtCraft en vivo, **sin Blender**).
- *(futuros canales)* — Solo agregan sus 1–2 skills propios, sus referencias y su `.mcp.json` / plugin local.

> **Piso Anti-Slop único (obligatorio en todos los proyectos):** [`IMPECCABLE-VIDEO-FLOOR.md`](IMPECCABLE-VIDEO-FLOOR.md) — reglas derivadas de `impeccable` (bans, superficie, tipografía, color/contraste, layout/carga cognitiva, motion y triaje de pulido) + reglas transferibles de `awwwards` y `jury` (test de póster, *motion verb*, momento firma, orientación < 3 s y QA ciego basado en evidencia).

## Skills universales (15 skills en `skills/`)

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
| **Alcance** | **`video-variants`** | Variaciones de edición para Trial Reels y sistema de miniaturas/A-B para YouTube. |

## Herramientas compartidas (`tools/`)

- `qa-export.ps1` — `ffprobe`, loudness `ebur128` (LUFS, True Peak, LRA), `silencedetect`, `blackdetect` y `freezedetect` con tramos en segundos, `verdict` PASS / REVIEW / FAIL (`-Strict` sale con 1 en FAIL; `-ExpectWidth/-ExpectHeight/-ExpectFps/-MinSec/-MaxSec`) y `contact-sheet.jpg` con timestamps.
- `master-audio.ps1` — Normaliza a -14 LUFS con True Peak <= -1,5 dBTP medido **después** de codificar AAC; itera ganancia y techo del limitador hasta cumplir.
- `render-episode.ps1` — Pipeline de un episodio HyperFrames: `sfx-cues` -> `hf-check` -> render -> `master-audio` -> `qa-export -Strict`.
- `hf-check.mjs` — `hyperframes check --json` resumido y ordenado (errores primero); sale con 1 si hay errores.
- `sfx-catalog.mjs` — Analiza toda la biblioteca de SFX (duración, onset, pico, cola a -40 dB, licencia y autor desde `INDEX.csv` / `ATTRIBUTION.csv`) en `assets/sfx/catalog.json` (no versionado; incremental).
- `sfx-find.mjs` — Busca en el catálogo por palabras, duración y licencia (`--free` = CC0 o generado).
- `sfx-cues.mjs` — Convierte `motion/cues.json` en `<audio>` alineados por onset o pico, copia los archivos, avisa de huecos, repeticiones, lechos largos y licencias, y escribe `credits.txt` (atribuciones BY obligatorias).
- `backup-scene.ps1` — Copia con timestamp antes de mutaciones grandes por MCP.
- `transcribe.ps1` — Wrapper ligero sobre `studio-audio` (`.venv` existente en `studio-motor-video/workers/audio/`).
- `cut-clips.ps1` — Corta clips desde `clips.json` con `ffmpeg` (`-Vertical` para crop centrado 1080×1920).
- `new-niche.ps1 -Name <slug> -Niche "<descripción>"` — Crea `<slug>-video-suite\` desde `templates/niche/` con los skills, la música y los SFX compartidos enlazados; el agente adapta la estructura en el primer arranque.
- **SFX generales compartidos (`assets/sfx/`):** `ui/` (14 WAV CC0 Kenney + licencia), `whooshes/`, `risers/` e `impacts/` (generados con `earshot`). Cada suite los enlaza por **junctions de Windows** y mantiene solo sus SFX de nicho (p. ej. `game-cues/` en Minecraft, `brand/` en Agency).
- **SFX CLI (`earshot`):** instalado como `uv tool` (CPU-only, base sin MCP ni `[listen]`) para generar nuevos efectos en `_shared/assets/sfx/` (no usar en Roblox).
