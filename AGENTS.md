# AGENTS.md — Monorepo `video-ia`

Reglas de entrada para **Claude Code** y **Antigravity** (y cualquier otro agente) cuando la sesión se abre en la raíz del monorepo.

## Regla de workspace (Claude Code y Antigravity)

- **Para producir un episodio, abre el agente dentro de la carpeta de la suite** (`agency-video-suite/` o `minecraft-video-suite/`). Sus skills (`.agents/skills/` y `.claude/skills/`), hooks (`.agents/hooks.json`) y servidores MCP aislados (`.mcp.json` / `.agents/plugins/`) solo se cargan automáticamente cuando el workspace apunta a esa suite.
- Si trabajas desde esta raíz (`video-ia/`), lee **obligatoriamente** antes de actuar:
  1. [`_shared/WORKFLOW.md`](_shared/WORKFLOW.md) — etapas, paridad de subsesiones (`start_session` en Claude Code · `invoke_subagent` `self`/`inherit` en Antigravity) y disciplina común de ejecución.
  2. [`_shared/IMPECCABLE-VIDEO-FLOOR.md`](_shared/IMPECCABLE-VIDEO-FLOOR.md) — piso Anti-Slop único.
  3. El `AGENTS.md` y `docs/WORKFLOW.md` de la suite correspondiente (`agency-video-suite/AGENTS.md` o `minecraft-video-suite/AGENTS.md`).

## Disciplina común (paridad de calidad)

- **Ejecuta directo y verifica con evidencia** (`hf-check.mjs`, `check_scene.py`, `qa-export.ps1`) antes de dar algo por bueno. Sin narrar planes largos ni crear archivos `.md` no pedidos.
- **Un bloque por sesión limpia, sin worktree:** nunca amontones historia, storyboard, animación, sonido y montaje en una sola conversación larga.
- **Pregunta antes de gastar** *(usuario, 2026-12-28)*. Si el pedido se puede leer de dos formas, le falta una referencia o un dato, contradice algo aprobado o rehace algo aprobado, pregunta antes de tocar nada y di en una línea qué costaría equivocarse. No es para lo que se resuelve mirando un archivo.
- **Para si el gasto se dispara:** dos intentos fallidos sobre lo mismo, o el usuario repitiendo una corrección, significan parar y pedir referencia (cuadro, imagen, texto exacto). Si una forma más barata de pedirlo ahorra mucho, dilo. En Claude Code lo avisa solo el hook `_shared/tools/freno_gasto.py`; en Antigravity se cumple a mano.
- **Cuota semanal (ver [`_shared/workflow/ahorro-contexto.md`](_shared/workflow/ahorro-contexto.md)):** `Opus` solo para criterio creativo (`Historia`, `Storyboard`, bloqueos); `Sonnet` para ejecución, cambios, sonido, montaje, render y auditoría de scripts. Imágenes en `Read` siempre como **JPEG `q=82`, ≤ `1280 px`** (recorte `.png` solo para detalle fino); prohibido `cat` de múltiples archivos en `Bash`; cerrar y abrir subsesión limpia al llegar a `180–200k` o tras `1` compactación.
- **Sin llamadas de trámite:** la lista de tareas, las preguntas y las lecturas van en el mismo mensaje que la siguiente acción.
- **Entrega corta y transparente:** veredicto + cifras medidas + decisiones tomadas sin preguntar / reglas dobladas + máximo **3** arreglos pendientes (o «Listo para aprobar»).
- **Reglas antes que efectos:** si un borrador sale plano o recargado, corrige con restricciones concretas y preview del tramo tocado, nunca apilando efectos ni herramientas externas de pago no pedidas.
