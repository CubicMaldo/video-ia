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
- **Entrega corta y transparente:** veredicto + cifras medidas + decisiones tomadas sin preguntar / reglas dobladas + máximo **3** arreglos pendientes (o «Listo para aprobar»).
- **Reglas antes que efectos:** si un borrador sale plano o recargado, corrige con restricciones concretas y preview del tramo tocado, nunca apilando efectos ni herramientas externas de pago no pedidas.
