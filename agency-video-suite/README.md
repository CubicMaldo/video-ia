# Agency Video Suite (Webs & SaaS)

Suite modular (Skills + Hooks + estructura de carpetas) para producir videos enfocados en **vender páginas web, servicios de agencia y productos SaaS**, **sin Blender** para ahorrar tokens.

## Enfoque actual (diciembre 2026)

- **Principal: estructura de carpetas.** Dejamos de producir los videos a través de harnesses y pasamos a una estructura de carpetas en la que todo es un archivo versionable: `brief.md`, `script.md` y `facts.md` (método SCRIPT), un kit de componentes reutilizable en `assets/hud-templates/agency-kit/` y las escenas en HyperFrames (HTML + GSAP → MP4) dentro de `episodes/<ep>/motion/`. Por ahora funciona mejor que el enfoque anterior y está dando buenas salidas desde el principio: el piloto `episodes/test-01/` (24 s, sin voz ni footage) pasó QA y `video-jury` sin P0.
- **En prueba: piloto MCP.** En paralelo seguimos probando ArtCraft en vivo (`FigCraft`, `EffectCraft`, `FilmCraft`) a través de los MCPs de `.mcp.json`. Es un piloto todavía: no es la vía por defecto hasta que dé salidas comparables.

## Estructura

```text
agency-video-suite/
├── README.md                              # Este mapa
├── AGENTS.md                              # Reglas operativas para cualquier agente
├── .mcp.json                              # 3 MCPs ArtCraft en vivo para Claude Code (sin Blender)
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
│   ├── BRIEF.md                           # Objetivo comercial, formatos y decisiones abiertas
│   └── TOOLS.md                           # MCPs en vivo (puertos 9877/9878) y herramientas
├── tools/
│   ├── open-suite.ps1                     # Abre EffectCraft, FigCraft y FilmCraft (--control 9878)
│   ├── check-env.ps1                      # Diagnóstico del entorno (vía principal + piloto MCP)
│   ├── session-start-hook.ps1             # Hook SessionStart (JSON camelCase)
│   ├── new-episode.ps1                    # Crea episodes/<ep> desde _template + kit + fuentes (-SyncKit refresca)
│   ├── render-episode.ps1                 # cues -> check -> render -> master -> QA (forwarder a _shared)
│   ├── master-audio.ps1                   # Forwarder: -14 LUFS / TP <= -1.5 medido tras AAC
│   ├── qa-export.ps1                      # Forwarder: report.json con veredicto + contact sheet con tiempos
│   ├── backup-scene.ps1                   # Forwarder -> ..\_shared\tools\backup-scene.ps1
│   └── transcribe.ps1                     # Forwarder -> ..\_shared\tools\transcribe.ps1
├── references/                            # Referencias visuales reales de marca (por poblar)
│   └── thumbnails/                        # Referencias de miniaturas (+ refs.csv)
├── assets/                                # demos, hud-templates, sfx, music, fonts, brand
│   └── thumbnail-templates/               # Sistema de plantillas de miniaturas
│   └── hud-templates/agency-kit/          # Kit: kit.css (tokens + componentes), kit.js (helpers K.*), fuentes, showcase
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
3. Escribir `brief.md`, `script.md` y `facts.md` con el método SCRIPT; construir las escenas en `motion/compositions/` con el kit; colocar los SFX en `motion/cues.json` (buscar sonidos con `node ..\_shared\tools\sfx-find.mjs whoosh --free --max-dur 1.5`).
4. Render, master de audio y QA en un comando:
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\render-episode.ps1 -Name ep-02
   ```
5. Aplicar `video-jury` sobre `qa/report.json` y `qa/contact-sheet.jpg`; si hay SFX con licencia BY, copiar `credits.txt` en la publicación.

Cambiar la identidad visual (colores, fuentes, radios, patrones de fondo) se hace solo en el bloque `.k { ... }` de `assets/hud-templates/agency-kit/assets/kit.css`; después `new-episode.ps1 -Name <ep> -SyncKit` lo lleva a cada episodio.

## Piloto MCP

1. Abrir las 3 GUIs de ArtCraft: Abrir las 3 GUIs de ArtCraft:
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\open-suite.ps1
   ```
2. Abrir esta carpeta como **workspace activo** en Antigravity (o con Claude Code para cargar `.mcp.json` y `.claude/skills`).
3. Antes de fijar colores, fuentes y plantillas definitivas, añadir 2–3 capturas reales de referencia en `references/`.
