# Agency Video Suite (Webs & SaaS)

Suite modular (Skills + Hooks + estructura de carpetas) para producir videos enfocados en **vender páginas web, servicios de agencia y productos SaaS**. Cada video se dirige por planos y animación ([docs/WORKFLOW.md](docs/WORKFLOW.md)).

## Enfoque actual (diciembre 2026)

- **Estructura de carpetas + motores de primera clase (sin harness, sin Higgsfield):** cada episodio vive en `episodes/<ep>/` (`brief.md`, `script.md`, `facts.md`, `boards/`, `motion/`, `edit/`, `exports/`) y usa las herramientas que mejor resuelvan cada plano:
  - **HyperFrames (`motion-kit` v4 `window.AM` + catálogo local de `452` moves @ `60 fps`):** UI motion programático, demos HTML, mapas reales, auditorías y gráficas (`episodes/test-01/`, `episodes/candela-promo-v2/`).
  - **EffectCraft (`effectcraft` MCP `9877` / `.ectemplate`):** planos *hero*, motion blur óptico, cámara 3D, reflejos físicos y compositing avanzado.
  - **FilmCraft (`filmcraft` MCP `9878` + `montaje.py`):** **timeline editable** para voz grabada, talking-head, B-roll, capas sueltas de SFX, subtítulos y ensamblaje híbrido.
  - **Blender (`blender` MCP):** solo objetos 3D de verdad, compuestos después en EffectCraft.
  - **FigCraft (`figcraft` MCP `9879`):** diseño estático, comparativas y miniaturas.
- **Paridad Claude Code y Antigravity:** abre siempre esta carpeta (`agency-video-suite/`) como workspace activo para cargar `AGENTS.md` + `CLAUDE.md`, `.mcp.json` / `.agents/plugins/agency-video-mcp/`, `.agents/hooks.json` y los skills compartidos.

## Estructura

```text
agency-video-suite/
├── README.md                              # Este mapa
├── AGENTS.md                              # Reglas operativas para cualquier agente
├── CLAUDE.md                              # Enlace @AGENTS.md para paridad en Claude Code
├── .mcp.json                              # MCPs en vivo para Claude Code (ArtCraft y Blender)
├── .agents/
│   ├── hooks.json                         # Hook SessionStart (suite-session-check)
│   ├── plugins/
│   │   └── agency-video-mcp/              # Plugin local de Antigravity (isGlobal: false)
│   │       ├── plugin.json
│   │       └── mcp_config.json
│   └── skills/                            # 2 skills propios + junctions a ..\_shared\skills\
│       ├── agency-style-sales/            # (propio) Dirección visual B2B/SaaS + reglas fondo cámara
│       ├── agency-screen-demo/            # (propio) Demos reales de webs/SaaS, antes/después, UI zooms
│       └── humanizer, script-*, video-*   # (junctions compartidos)
├── docs/
│   ├── WORKFLOW.md                        # Flujo de Agency (HyperFrames · EffectCraft · FilmCraft)
│   ├── PIEZAS.md                          # motion-kit v4, catálogo HyperFrames, EffectCraft y librerías MIT
│   ├── BRIEF.md                           # Objetivo comercial, formatos y estado de la base
│   └── TOOLS.md                           # HyperFrames, MCPs ArtCraft (9877/9878/9879) y herramientas
├── tools/
│   ├── open-suite.ps1                     # Abre EffectCraft, FigCraft y FilmCraft (--control 9878)
│   ├── check-env.ps1                      # Diagnóstico del entorno (HyperFrames + ArtCraft + paridad)
│   ├── session-start-hook.ps1             # Hook SessionStart (JSON camelCase, conteo recursivo de refs)
│   ├── new-episode.ps1                    # Crea episodes/<ep> desde _template + kit + motion-kit + fuentes (-SyncKit)
│   ├── render-episode.ps1                 # cues -> check -> render -> master -> QA (forwarder a _shared)
│   ├── export-timeline.ps1                # Export final de FilmCraft + master + QA (forwarder a _shared)
│   ├── master-audio.ps1                   # Forwarder: -14 LUFS / TP <= -1.5 medido tras AAC
│   ├── qa-export.ps1                      # Forwarder: report.json con veredicto + contact sheet con tiempos
│   ├── backup-scene.ps1                   # Forwarder -> ..\_shared\tools\backup-scene.ps1
│   └── transcribe.ps1                     # Forwarder -> ..\_shared\tools\transcribe.ps1
├── references/                            # 8 creadores, 34 Reels medidos + agency-animation-patterns.md
│   └── thumbnails/                        # Referencias de miniaturas (+ refs.csv)
├── assets/                                # demos, hud-templates, sfx, music, fonts, brand
│   └── thumbnail-templates/               # Sistema de plantillas de miniaturas
│   └── hud-templates/agency-kit/          # Kit: kit.*, motion-kit.* (window.AM v4), fuentes, showcase y tests
└── episodes/
    ├── retention-tracker.csv              # Tracking de hooks, retención y conversiones/CTA
    ├── test-01/                           # Piloto con estructura de carpetas (SCRIPT + kit + HyperFrames)
    └── _template/                         # brief/script/facts + motion/ (index, frame, hook, body, payoff, cues.json)
        └── (incluye thumbnails/ y variants.csv para Trial Reels y A/B)
```

## Inicio rápido (vía principal)

1. Verificar entorno:
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\check-env.ps1
   ```
2. Crear el episodio (copia la plantilla, el kit y las fuentes):
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\new-episode.ps1 -Name ep-02 -Duration 22
   ```
3. Llenar la dirección en `brief.md`, la lista de planos en `boards/storyboard.md` y `facts.md` (`script.md` con el método SCRIPT si hay voz); construir las escenas de HyperFrames en `motion/compositions/` con el kit. Los sonidos van en FilmCraft; en una pieza sin timeline, en `motion/cues.json` (buscar sonidos con `node ..\_shared\tools\sfx-find.mjs whoosh --free --max-dur 1.5`).
4. En una pieza sin timeline, render, master de audio y QA en un comando:
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\render-episode.ps1 -Name ep-02
   ```
5. Aplicar `video-jury` sobre `qa/report.json` y `qa/contact-sheet.jpg`; si hay SFX con licencia BY, copiar `credits.txt` en la publicación.

Cambiar la identidad visual (colores, fuentes, radios, patrones de fondo) se hace solo en el bloque `.k { ... }` de `assets/hud-templates/agency-kit/assets/kit.css`; después `new-episode.ps1 -Name <ep> -SyncKit` lo lleva a cada episodio.

## ArtCraft en vivo (EffectCraft · FilmCraft · FigCraft)

1. Abrir las 3 GUIs con control MCP activo (o usar `-Only FilmCraft` / `-Only EffectCraft`):
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\open-suite.ps1
   ```
2. Abrir esta carpeta (`agency-video-suite/`) como **workspace activo** en Antigravity o Claude Code para cargar `.mcp.json` / `.agents/plugins/agency-video-mcp/`, `.agents/hooks.json` y los skills.
3. Para timeline editable (voz, B-roll, SFX sueltos o mezcla HyperFrames + EffectCraft): `python ..\_shared\tools\montaje.py episodes\<ep>` y, solo al pedir exportar, `tools\export-timeline.ps1 -EpisodeDir episodes\<ep>`.
