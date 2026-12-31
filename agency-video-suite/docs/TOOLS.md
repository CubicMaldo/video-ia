# Herramientas — Agency Video Suite

## Motores de primera clase (HyperFrames · EffectCraft · FilmCraft · FigCraft)

### 1. HyperFrames (UI motion programático @ `60 fps`)
Las escenas se escriben como HTML + CSS + GSAP en `episodes/<ep>/motion/` y se renderizan con la skill `hyperframes`. Los componentes salen de `assets/hud-templates/agency-kit/` (**`kit.css`**, **`kit.js`** `window.K`, **`motion-kit.css`** y **`motion-kit.js`** `window.AM` v4 — catálogo completo en [`PIEZAS.md`](PIEZAS.md)), más los **`452` bloques/componentes** del catálogo local de HyperFrames (`catalog` / `add`).

| Herramienta | Qué hace |
| :--- | :--- |
| `tools/new-episode.ps1 -Name <ep> -Duration <s>` | Crea el episodio desde `_template`, copia `kit.*`, `motion-kit.*` y fuentes OFL. `-SyncKit` actualiza el kit de un episodio existente. |
| `node ..\_shared\skills\hyperframes\scripts\plugin-cli.mjs catalog --query "<inglés>" --json` | Busca bloques y componentes ya construidos en el catálogo local de HyperFrames (sin subir nada). Instalar en `motion/` con `add <name>`. |
| `node ..\_shared\tools\sfx-find.mjs <palabras> [--free] [--max-dur s]` | Busca en el catálogo de SFX (onset, pico, cola, licencia). |
| `node ..\_shared\tools\sfx-cues.mjs episodes\<ep>\motion` | Lee `cues.json`, alinea por onset/pico, escribe `<audio>`, avisa de huecos/repeticiones/licencias y genera `credits.txt`. |
| `node ..\_shared\tools\hf-check.mjs episodes\<ep>\motion` | `hyperframes check` resumido (errores primero). |
| `tools/render-episode.ps1 -Name <ep>` | Cues, check, render, master y QA estricto en un comando (`-Quality draft -SkipCues` para borrador mudo). |
| `tools/master-audio.ps1` | Delega en `..\_shared\tools\`: normaliza a `-14 LUFS` / `≤ -1,5 dBTP` medido después de codificar AAC. |
| `tools/qa-export.ps1` | Delega en `..\_shared\tools\`: `report.json` (`PASS`/`REVIEW`/`FAIL`, silencios, negros, congelados, LRA) y `contact-sheet.jpg` con timestamps. |
| `python ..\_shared\tools\tempo.py <mp4> --tail 1.2` | Mide `%` de área visual cambiando cada `200 ms` (adaptado de `Leonxlnx/cinetic`, MIT) y detecta tramos dormidos que `freezedetect` no atrapa. |
| `node ..\_shared\tools\sfx-catalog.mjs` | Reconstruye `_shared/assets/sfx/catalog.json` tras añadir SFX nuevos. |

### 2. ArtCraft en vivo y CLI (`EffectCraft`, `FilmCraft`, `FigCraft`)

Usables solas o combinadas con HyperFrames en cualquier episodio. Lánzalas siempre con `tools/open-suite.ps1` para activar el control MCP:

| Herramienta / MCP | Modo en vivo / CLI | Uso en Agency |
| :--- | :--- | :--- |
| **`effectcraft`** (`9877`) | `effectcraft-cli.exe mcp --bridge 9877` · `effectcraft-cli render --template T.ectemplate --values V.json` | Planos *hero*, motion blur físico/direccional, cámara 3D, iluminación/reflejos, zooms de pantalla, compositing complejo o piezas completas. Exporta MP4 o ProRes/PNG alfa hacia FilmCraft o HyperFrames. |
| **`filmcraft`** (`9878`) | `filmcraft-cli.exe --bridge 127.0.0.1:9878 mcp` + `..\_shared\tools\montaje.py` + `tools\export-timeline.ps1` | **Timeline editable** para voz grabada (`voice-clean.py`), talking-head, B-roll (`broll.py`), capas sueltas de SFX (`sfx_mix.py`), subtítulos (`assets/subtitulos.json`) y ensamblaje híbrido HyperFrames + EffectCraft. |
| **`figcraft`** (`9879`) | `figcraft-cli.exe mcp --attach 9879` *(activar `Preferences > AI agents`)* | Composición estática, comparativas antes/después, redlines, moodboards y miniaturas (`assets/thumbnail-templates/`). |

Lanzador rápido (abre las 3 o usa `-Only FilmCraft` / `-Only EffectCraft`):
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\open-suite.ps1
```

### 3. Blender (`blender` MCP, `uvx mcp-for-blender`)
Solo para objetos 3D de verdad. `open-suite.ps1` no lo abre aquí: se abre aparte y se conecta en *View3D > Sidebar > MCP for Blender*.

## Paridad Claude Code y Antigravity

- **Reglas de entrada:** `AGENTS.md` + `CLAUDE.md` (`@AGENTS.md`) + `..\_shared\WORKFLOW.md`.
- **MCPs aislados al proyecto (nunca globales):** Claude Code lee `.mcp.json`; Antigravity lee `.agents/plugins/agency-video-mcp/`.
- **Skills compartidos:** `.agents/skills/` enlaza `..\_shared\skills\` por junctions y `.claude/skills` apunta a `.agents/skills/`.
- **Verificación del entorno:** `powershell -ExecutionPolicy Bypass -File .\tools\check-env.ps1`.
- **Tools delegados a `..\_shared\tools\`:** `qa-export.ps1`, `master-audio.ps1`, `export-timeline.ps1`, `backup-scene.ps1`, `transcribe.ps1` y `cut-clips.ps1`.
