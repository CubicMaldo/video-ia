# AGENTS.md — __NICHE_NAME__

Reglas operativas para cualquier agente en esta carpeta. Descripción del nicho: `docs/BRIEF.md`.

## Primer arranque (borra esta sección al terminar)

Esta carpeta es un esqueleto genérico. Adáptala al nicho antes de producir el primer video:

1. Lee `docs/BRIEF.md` y pregunta solo lo que falte: audiencia, plataforma y formato, idioma, objetivo, si hay cámara o voz.
2. Reúne **≥ 3 referencias reales del nicho** y **mídelas cuadro a cuadro** (FPS, cortes/min, LUFS, curvas, tiempos y *spritesheets*) en `references/animation-patterns.md`. No te quedes solo en resúmenes en prosa ni inventes estilo.
3. Revisa licencias (`sources.txt`), permisos y veracidad de datos/assets antes de diseñar.
4. Cambia la estructura según el contenido: añade lo que haga falta (p. ej. `blender/`, `demos/`, `assets/worlds/`) y borra lo que sobre de `episodes/_template/`.
5. Crea **1–2 skills propios** en `.agents/skills/<nicho>-*` (estilo y técnica), una librería reutilizable y **1–3 *benchmarks* visuales (`preview`)** compuestos sobre escena real en `docs/PIEZAS.md`. Añade a `.mcp.json` solo los MCP del proyecto (nunca globales).
6. Define el estilo de subtítulos en `assets/subtitulos.json` a partir de las referencias (formato en `../_shared/tools/montaje.py`, ejemplo en `../minecraft-video-suite/assets/subtitulos.json`).
7. Rellena `docs/WORKFLOW.md` (valores por defecto, FPS, 3 niveles de fidelidad visual y reglas de oficio) y actualiza este archivo con las reglas reales del nicho.

## Cómo se trabaja un video

**Todo episodio sigue el [flujo común](../_shared/WORKFLOW.md) y lo propio del nicho en [docs/WORKFLOW.md](docs/WORKFLOW.md).** Léelos junto con [docs/PIEZAS.md](docs/PIEZAS.md) y [references/animation-patterns.md](references/animation-patterns.md) antes de empezar o continuar uno:

- Una etapa a la vez, con entrega y espera de aprobación: historia, boceto animado, lámina, borrador, sonidos (propios y externos, juntos), voz y montaje. Los cambios se piden en una sola lista por versión.
- Un episodio no se hace entero en una sola conversación: la sesión principal abre una subsesión limpia por bloque (`start_session` en Claude Code · `invoke_subagent` `self`/`inherit` en Antigravity). Ver «Sesiones» y «Disciplina común de ejecución» en el flujo común.
- El render entra en el timeline en cuanto existe; ahí se añaden, como clips sueltos, primero los sonidos, después la voz y al final los subtítulos. No se exporta hasta que el usuario lo pida.
- Una corrección que pueda repetirse se añade al flujo y, si se puede comprobar, a la herramienta que toque.

## Principios

1. Cada episodio es una carpeta de archivos en `episodes/<ep>/` (copia de `_template`), sin harness propio.
2. Cero suposiciones visuales. Cumple [`..\_shared\IMPECCABLE-VIDEO-FLOOR.md`](../_shared/IMPECCABLE-VIDEO-FLOOR.md).
3. Guion con el método SCRIPT: `script-method` → `script-brief` → `script-hooks` → `script-structure` → `script-retention` → `script-proof` → `script-track`.
4. Todo export pasa por `tools/qa-export.ps1` y `video-jury`.
5. Con el master aprobado: `video-variants` (Trial Reels + miniaturas).
6. **Storyboard antes de animar:** ninguna animación completa empieza sin storyboard aprobado; sigue la skill `storyboard` (primero escrito, después el boceto animado y al final la lámina, real o generada).
