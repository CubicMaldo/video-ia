# Minecraft Video Suite

Suite modular (sin harness ni motor propio) para producir videos *faceless* de Minecraft con historias cortas animadas en Blender, edición y *motion graphics* — operando herramientas reales mediante **MCPs + Skills + Hooks**.

## Qué reemplaza

Esta carpeta descarta los prototipos anteriores basados en orquestadores rígidos o motores propios:
- `Studio Motor Video` (motor de escenas propio en código; salidas visuales no convincentes para este estilo).
- `ArtCraft Video Studio` (`studio.py`; harness rígido). De allí solo se rescata el enfoque de **MCPs nativos de ArtCraft** y la referencia a transcripción local.

## Estructura

```text
minecraft-video-suite/
├── AGENTS.md          # Reglas para cualquier agente
├── docs/              # WORKFLOW (flujo), PIEZAS (catálogo), TOOLS (inventario), COLAB (render), BRIEF (objetivo)
├── .agents/skills/    # Skills propios (mc-*) y junctions a ..\_shared\skills\ ; .claude/skills apunta aquí
├── .mcp.json          # MCPs de este proyecto para Claude Code
├── tools/
│   ├── mc_shots.py    # Construye, revisa y renderiza boceto, lámina, borrador, lámina final, Colab y video limpio
│   ├── mc_sfx.py      # Capas de sonido
│   ├── colab-render.ps1, qa-export.ps1, export-timeline.ps1, check-env.ps1, open-suite.ps1…
│   └── blender/       # Librería mc_*.py: personajes, lugares, terreno real, mobs de mods, partículas
├── references/        # Estilos y capturas de referencia, con índice en su README
├── assets/            # Rigs, packs de texturas, mods, sonidos, fuentes, plantillas
└── episodes/
    ├── _template/     # Se copia para cada episodio
    ├── test-1.0-mc/   # Modelo aprobado de principio a fin
    └── ep04-sift/     # Modelo de mundo real y mod (en producción)
```

## Inicio rápido

1. **Verificar entorno:**
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\check-env.ps1
   ```
2. **MCPs aislados solo a este proyecto (cero gasto de tokens en otros repos):**
   - **Antigravity:** ya están empaquetados en el plugin de workspace `.agents/plugins/minecraft-video-mcp/` (`isGlobal: false`). Basta abrir esta carpeta como **workspace activo**; **no** agregues estos servidores a `~/.gemini/config/mcp_config.json`.
   - **Claude Code:** ya están en `.mcp.json` en la raíz de este proyecto (alcance de proyecto; **no** en `mcpServers` global de `~/.claude.json`). Al abrir Claude Code aquí, aprueba solo los servidores que necesites.
3. **Empezar un episodio:** copia `episodes/_template` y sigue [docs/WORKFLOW.md](docs/WORKFLOW.md). `tools/mc_shots.py` usa Blender sin ventana; el addon `MCP for Blender` solo hace falta para trabajar en una escena abierta.
4. **Validar cualquier export:**
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\qa-export.ps1 -VideoPath .\episodes\<ep>\exports\<archivo>.mp4
   ```

## Documentación clave

- [docs/BRIEF.md](docs/BRIEF.md) — Qué se busca, formatos y límites.
- [docs/TOOLS.md](docs/TOOLS.md) — Estado verificado de cada herramienta y qué falta instalar.
- [docs/WORKFLOW.md](docs/WORKFLOW.md) — Etapas, comandos, reglas y errores que ya pasaron.
- [docs/PIEZAS.md](docs/PIEZAS.md) — Gestos, cámaras, lugares y sonidos para reutilizar.
