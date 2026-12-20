# AGENTS.md — __NICHE_NAME__

Reglas operativas para cualquier agente en esta carpeta. Descripción del nicho: `docs/BRIEF.md`.

## Primer arranque (borra esta sección al terminar)

Esta carpeta es un esqueleto genérico. Adáptala al nicho antes de producir el primer video:

1. Lee `docs/BRIEF.md` y pregunta solo lo que falte: audiencia, plataforma y formato, idioma, objetivo, si hay cámara o voz.
2. Pide 2–3 referencias reales del nicho (video en `references/`, miniaturas en `references/thumbnails/`). No inventes estilo.
3. Cambia la estructura según el contenido: añade lo que haga falta (p. ej. `blender/`, `demos/`, `assets/worlds/`) y borra lo que sobre de `episodes/_template/`.
4. Crea 1–2 skills propios en `.agents/skills/<nicho>-*` (estilo y técnica), y `.mcp.json` solo si hace falta un MCP.
5. Actualiza este archivo con las reglas reales del nicho.

## Principios

1. Cada episodio es una carpeta de archivos en `episodes/<ep>/` (copia de `_template`), sin harness propio.
2. Cero suposiciones visuales. Cumple [`..\_shared\IMPECCABLE-VIDEO-FLOOR.md`](../_shared/IMPECCABLE-VIDEO-FLOOR.md).
3. Guion con el método SCRIPT: `script-method` → `script-brief` → `script-hooks` → `script-structure` → `script-retention` → `script-proof` → `script-track`.
4. Todo export pasa por `tools/qa-export.ps1` y `video-jury`.
5. Con el master aprobado: `video-variants` (Trial Reels + miniaturas).
6. **Storyboard antes de animar:** ninguna animación completa empieza sin storyboard aprobado; sigue la skill `storyboard` (primero escrito, después preguntar si el visual es real o generado).
