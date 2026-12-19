# Minecraft Video Suite

Suite modular (sin harness ni motor propio) para producir videos *faceless* de Minecraft con edición, *motion graphics*, *pacing* y planos 3D inspirados en el lenguaje visual de SpeedSilver — operando herramientas reales mediante **MCPs + Skills + Hooks**.

## Qué reemplaza

Esta carpeta descarta los prototipos anteriores basados en orquestadores rígidos o motores propios:
- `Studio Motor Video` (motor de escenas propio en código; salidas visuales no convincentes para este estilo).
- `ArtCraft Video Studio` (`studio.py`; harness rígido). De allí solo se rescata el enfoque de **MCPs nativos de ArtCraft** y la referencia a transcripción local.

## Estructura

```text
minecraft-video-suite/
├── README.md                              # Este mapa
├── AGENTS.md                              # Reglas operativas para cualquier agente
├── .mcp.json                              # MCPs por proyecto para Claude Code (sin tocar config global)
├── .agents/
│   ├── hooks.json                         # Hooks de ciclo de vida para Antigravity
│   ├── plugins/
│   │   └── minecraft-video-mcp/           # Plugin local de Antigravity (MCPs solo en este workspace)
│   │       ├── plugin.json
│   │       └── mcp_config.json
│   └── skills/                            # 2 skills propios + junctions a ..\_shared\skills\
│       ├── mc-style-speedsilver/          # (propio)
│       ├── mc-blender-cinematic/          # (propio)
│       └── humanizer, script-*, video-*   # (junctions compartidos)
├── docs/
│   ├── BRIEF.md                           # Objetivo, formatos sin audiencia previa y decisiones abiertas
│   ├── TOOLS.md                           # Inventario verificado de apps, MCPs, addons y faltantes
│   └── WORKFLOW.md                        # Flujo idea -> guion -> audio -> 3D/MG -> edición -> QA
├── tools/
│   ├── check-env.ps1                      # Diagnóstico real de herramientas, MCPs y addons
│   ├── qa-export.ps1                      # QA post-export: ffprobe, LUFS/TP, silencios, negros, contact sheet
│   ├── backup-scene.ps1                   # Copia de seguridad con timestamp antes de editar escenas
│   └── session-start-hook.ps1             # Hook SessionStart (JSON camelCase)
├── references/                            # Capturas y timestamps reales de SpeedSilver (por poblar)
│   └── thumbnails/                        # Referencias de miniaturas (+ refs.csv)
├── assets/                                # Librería compartida: worlds, rigs, hud-templates, sfx, music, fonts
│   └── thumbnail-templates/               # Sistema de plantillas de miniaturas
└── episodes/
    └── _template/                         # Plantilla por episodio (brief, guion, blender, motion, edit, exports, qa)
        └── (incluye thumbnails/ y variants.csv para Trial Reels y A/B)
```

## Inicio rápido

1. **Verificar entorno:**
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\check-env.ps1
   ```
2. **MCPs aislados solo a este proyecto (cero gasto de tokens en otros repos):**
   - **Antigravity:** ya están empaquetados en el plugin de workspace `.agents/plugins/minecraft-video-mcp/` (`isGlobal: false`). Basta abrir esta carpeta como **workspace activo**; **no** agregues estos servidores a `~/.gemini/config/mcp_config.json`.
   - **Claude Code:** ya están en `.mcp.json` en la raíz de este proyecto (alcance de proyecto; **no** en `mcpServers` global de `~/.claude.json`). Al abrir Claude Code aquí, aprueba solo los servidores que necesites.
3. **Activar el addon en Blender:** abre Blender 4.5 → `View3D > Sidebar > MCP for Blender` e inicia el servidor socket antes de usar el MCP `blender`.
4. **Siguiente paso obligatorio (anti-slop):** añade 2–3 capturas y timestamps reales de SpeedSilver en `references/` antes de fijar paleta, tipografía y curvas en `.agents/skills/mc-style-speedsilver/SKILL.md`.
5. **Validar cualquier export:**
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\qa-export.ps1 -VideoPath .\episodes\ep01\exports\final.mp4
   ```

## Documentación clave

- [docs/BRIEF.md](docs/BRIEF.md) — Qué se busca, formatos y límites.
- [docs/TOOLS.md](docs/TOOLS.md) — Estado verificado de cada herramienta y qué falta instalar.
- [docs/WORKFLOW.md](docs/WORKFLOW.md) — Pipeline mínimo sin harness.
