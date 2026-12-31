# AGENTS.md — Agency Video Suite (Webs & SaaS)

Reglas operativas para cualquier agente en esta carpeta (Antigravity, Claude Code, Codex, OpenCode).

## Cómo se trabaja un video

**Todo episodio sigue el [flujo común](../_shared/WORKFLOW.md) y lo propio de Agencia/SaaS en [docs/WORKFLOW.md](docs/WORKFLOW.md).** Lee los dos, más [docs/PIEZAS.md](docs/PIEZAS.md), [references/INDEX.json](references/INDEX.json) y [references/agency-animation-patterns.md](references/agency-animation-patterns.md), antes de empezar o continuar uno:

- Un video se dirige **por planos y animación, no por guion**: dirección (tono, fichas y lo que no se puede perder), lista de planos, boceto animado, lámina, borrador por secuencias, montaje en FilmCraft, sonido y voz, y render final. Una etapa a la vez, con entrega y espera de aprobación; los cambios se piden en una sola lista por versión. Se marca en `brief.md`.
- Un episodio no se hace entero en una sola conversación: la sesión principal abre una subsesión limpia por bloque (`start_session` en Claude Code · `invoke_subagent` `self`/`inherit` en Antigravity). Ver «Sesiones» y «Disciplina común de ejecución» en el flujo común.
- **Stack de motores de primera clase (elegir o combinar según el episodio):**
  - **HyperFrames (`kit.css` + `kit.js` + `motion-kit.css` + `motion-kit.js` / `window.AM` + catálogo local `hyperframes catalog`)** a **`60 fps`** para UI motion programático, demos HTML, mapas reales, auditorías y gráficas (solo `30`/`24` si hay *live-action*).
  - **EffectCraft (`effectcraft` MCP / `.ectemplate`):** primera clase para planos *hero*, motion blur óptico/direccional, iluminación, cámara 3D, compositing avanzado o piezas completas cuando supere a HTML/CSS (export limpio MP4 o ProRes/PNG alfa hacia FilmCraft o HyperFrames).
  - **FilmCraft (`filmcraft` MCP + `../_shared/tools/montaje.py`):** primera clase para **timeline editable** (voz grabada, talking-head, B-roll, capas sueltas de SFX, subtítulos desde `assets/subtitulos.json` y ensamblaje híbrido de clips HyperFrames + EffectCraft + capturas).
  - **Blender (`blender` MCP):** solo para objetos 3D de verdad (teléfono, producto con volumen), que se componen en EffectCraft.
  - **FigCraft (`figcraft` MCP):** composición estática, comparativas, redlines y miniaturas.
- Prohibidas las escenas de solo rectángulos planos sobre fondo liso (`docs/WORKFLOW.md` Estándar v3). **Cero Higgsfield** ni herramientas SaaS generativas de pago no pedidas.
- Borrador en HyperFrames con `tools/render-episode.ps1 -Name <ep> -Quality draft -SkipCues -Fps 60 -Width <W> -Height <H>`; en EffectCraft/FilmCraft, render ligero del tramo o comp antes de añadir capas de sonido.
- No se hace el render `delivery` ni `export-timeline.ps1` hasta que el usuario pida exportar.
- Una corrección que pueda repetirse se añade al flujo común o, si es de este nicho, a `docs/WORKFLOW.md`.

## Principios

1. **Estructura de carpetas primero, sin harness.** Cada episodio vive en `episodes/<ep>/` como archivos: `brief.md`, `script.md`, `facts.md`, `boards/`, `motion/` (HyperFrames con `agency-kit` + `motion-kit` v4), `edit/` (FilmCraft/EffectCraft/voz) y `exports/`. **HyperFrames**, **EffectCraft** (`effectcraft`), **FilmCraft** (`filmcraft`) y **FigCraft** (`figcraft`) son herramientas de primera clase en esta suite: úsalas solas o combinadas según la lista de planos (arranque GUI en vivo con `tools/open-suite.ps1`). **Blender** (`blender` MCP) entra solo cuando un plano pide un objeto 3D de verdad.
2. **Vender exige confianza, no ruido.** Prioriza calma, claridad, prueba real (demos, auditorías, antes/después) y un CTA único y honesto. Nada de hype tipo gurú ni promesas sin evidencia. **Una sola cosa se mueve por golpe** y **reglas antes que efectos**.
3. **Cero suposiciones visuales + Impeccable Anti-Slop.** No fijes la paleta final ni tipografía sin revisar `references/`. Cumple **obligatoriamente** el piso único en [`..\_shared\IMPECCABLE-VIDEO-FLOOR.md`](../_shared/IMPECCABLE-VIDEO-FLOOR.md) antes de diseñar o animar (2 fuentes fijas + 3 colores fijos, sin *kicker/eyebrow*, sin texto gradiente, sin halos/glows offset 0, sin barras laterales de color, sin emojis como íconos, contraste ≥ 4.5:1 / 3:1, memoria ≤ 4 elementos, salida más rápida que entrada y *ease-out* natural).
4. **Método SCRIPT cuando hay voz o guion hablado** (compartido en `..\_shared\skills\`): `script-method` → `script-brief` → `script-hooks` → `script-structure` → `script-retention` → `script-proof` (con `humanizer` + `facts.md`) → `script-track`. Sin voz, manda la lista de planos; el texto en pantalla y las cifras pasan igual por `humanizer` + `facts.md`.
5. **Backup antes de mutar + QA con evidencia.** Episodio nuevo con `tools/new-episode.ps1`; los sonidos van en clips sueltos en FilmCraft, y `motion/cues.json` queda para una pieza sin timeline (nada de lechos en bucle; cada sonido responde a una acción visible). Un `verdict: FAIL` en `qa/report.json` bloquea la aprobación de `video-jury`.
6. **Identidad en un solo sitio.** Colores, fuentes, radios y patrones viven en el bloque `.k { ... }` de `kit.css`; las escenas usan `var(--k-*)`, nunca hex sueltos.
7. **Storyboard antes de animar:** ninguna animación completa empieza sin storyboard aprobado; sigue la skill `storyboard` (primero escrito, que aquí es la lista de planos, después el boceto animado y al final la lámina, real o generada).

## Skills disponibles

- **Propios de Agency / SaaS (`.agents/skills/`):**
  - `agency-style-sales` — Estilo comercial sobrio (web/SaaS B2B) + 6 reglas de fondo a cámara.
  - `agency-screen-demo` — Grabaciones reales de webs/SaaS, auditorías antes/después y zooms limpios en UI.
- **Compartidos desde `..\_shared\skills\` (vía junctions, sin duplicar):**
  - Escritura y método SCRIPT: `humanizer`, `script-method`, `script-brief`, `script-hooks`, `script-structure`, `script-retention`, `script-proof`, `script-track`.
  - Producción y QA: `storyboard`, `video-edit-blueprint`, `hyperframes`, `video-motion-graphics`, `video-pacing-edit`, `video-jury`.
  - Alcance: `video-repurpose-clips` y `video-variants` (con el master aprobado: variantes para Trial Reels en `episodes/<ep>/variants.csv`, miniaturas en `episodes/<ep>/thumbnails/`, referencias en `references/thumbnails/`, plantillas en `assets/thumbnail-templates/`).
