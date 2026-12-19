# Herramientas — Agency Video Suite

## Vía principal: HyperFrames sobre estructura de carpetas

Las escenas se escriben como HTML + GSAP en `episodes/<ep>/motion/` y se renderizan con la skill `hyperframes`. Los componentes salen de `assets/hud-templates/agency-kit/` (`kit.css` para estilos, `kit.js` expone `window.K` con animaciones reutilizables: `blurIn`, `popIn`, `words`, `whipIn`, `wipe`, `drawPath`, `highlight`, `strike`, `progress`, `countUp`, `typeOn`, `click`, `grow`, `clock`).

| Herramienta | Qué hace |
| :--- | :--- |
| `tools/new-episode.ps1 -Name <ep>` | Crea el episodio desde `_template`, copia kit y fuentes y rellena duración y textos fijos. `-SyncKit` actualiza el kit de un episodio existente. |
| `node ..\_shared\tools\sfx-find.mjs <palabras> [--free] [--max-dur s]` | Busca en el catálogo de SFX (onset, pico, cola, licencia). |
| `node ..\_shared\tools\sfx-cues.mjs episodes\<ep>\motion` | Lee `cues.json` (momento visual + sonido), alinea por onset o pico, escribe los `<audio>` entre `<!-- sfx:begin -->` y `<!-- sfx:end -->`, copia los archivos, avisa de huecos > 1,5 s, repeticiones y lechos largos, y genera `credits.txt`. |
| `node ..\_shared\tools\hf-check.mjs episodes\<ep>\motion` | `hyperframes check` resumido (errores primero). |
| `tools/render-episode.ps1 -Name <ep>` | Cues, check, render, master y QA estricto en un comando. |
| `tools/master-audio.ps1` | Normaliza a -14 LUFS con True Peak <= -1,5 dBTP medido después de codificar AAC (itera hasta cumplir). |
| `tools/qa-export.ps1` | `report.json` con `verdict` (PASS / REVIEW / FAIL), tramos de silencio, negro e imagen congelada, LRA y contact sheet con timestamps. |
| `node ..\_shared\tools\sfx-catalog.mjs` | Reconstruye `_shared/assets/sfx/catalog.json` (incremental; `--force` para todo). Ejecutar tras añadir SFX nuevos. |

## Piloto: MCPs en vivo y aislados al proyecto (SIN Blender)

| MCP | Modo en vivo | Requisito al abrir |
| :--- | :--- | :--- |
| **`effectcraft`** | `effectcraft-cli.exe mcp --bridge 9877` | Abrir EffectCraft con bridge en puerto `9877` |
| **`figcraft`** | `figcraft-cli.exe mcp --when-closed launch --automation-read-root <suite> --automation-write-root <suite>` | Permitir agentes en `Preferences > AI agents`; confinado a esta carpeta |
| **`filmcraft`** | `filmcraft-cli.exe --bridge 127.0.0.1:9878 mcp` | Abrir con `filmcraft.exe --control 9878` |

Lanzador rápido:
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\open-suite.ps1
```

- **Claude Code:** lee `.mcp.json` en la raíz (alcance de proyecto).
- **Antigravity:** lee `.agents/plugins/agency-video-mcp/` (`isGlobal: false`).
- **Tools compartidos:** `qa-export.ps1`, `backup-scene.ps1` y `transcribe.ps1` delegan en `..\_shared\tools\` (sin duplicar código).
