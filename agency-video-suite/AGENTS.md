# AGENTS.md — Agency Video Suite (Webs & SaaS)

Reglas operativas para cualquier agente en esta carpeta (Antigravity, Claude Code, Codex, OpenCode).

## Principios

1. **Estructura de carpetas primero, sin harness.** Cada episodio vive en `episodes/<ep>/` como archivos: `brief.md`, `script.md` y `facts.md`, escenas HyperFrames en `motion/` construidas con el kit `assets/hud-templates/agency-kit/` (componentes antes que escenas), y exports en `exports/`. Es el enfoque por defecto porque está dando las mejores salidas (referencia: `episodes/test-01/`). **ArtCraft en vivo** vía MCPs (`figcraft`, `effectcraft`, `filmcraft`) sigue en **prueba piloto**: úsalo solo cuando se pida. **No** agregues `blender` aquí salvo que un proyecto comercial lo exija explícitamente.
2. **Vender exige confianza, no ruido.** Prioriza calma, claridad, prueba real (demos, auditorías, antes/después) y un CTA único y honesto. Nada de hype tipo gurú ni promesas sin evidencia.
3. **Cero suposiciones visuales + Impeccable Anti-Slop.** No fijes la paleta final ni tipografía sin revisar `references/`. Cumple **obligatoriamente** el piso único en [`..\_shared\IMPECCABLE-VIDEO-FLOOR.md`](../_shared/IMPECCABLE-VIDEO-FLOOR.md) antes de diseñar o animar (2 fuentes fijas + 3 colores fijos, sin *kicker/eyebrow*, sin texto gradiente, sin halos/glows offset 0, sin barras laterales de color, sin emojis como íconos, contraste ≥ 4.5:1 / 3:1, memoria ≤ 4 elementos, salida más rápida que entrada y *ease-out* natural).
4. **Método SCRIPT obligatorio** (compartido en `..\_shared\skills\`): `script-method` → `script-brief` → `script-hooks` → `script-structure` → `script-retention` → `script-proof` (con `humanizer` + `facts.md`) → `script-track`.
5. **Audio primero + Backup antes de mutar + QA con evidencia.** Episodio nuevo con `tools/new-episode.ps1`; SFX solo vía `motion/cues.json` (nada de lechos en bucle; cada sonido responde a una acción visible); render, master y QA con `tools/render-episode.ps1`. Un `verdict: FAIL` en `qa/report.json` bloquea la aprobación de `video-jury`.
6. **Identidad en un solo sitio.** Colores, fuentes, radios y patrones viven en el bloque `.k { ... }` de `kit.css`; las escenas usan `var(--k-*)`, nunca hex sueltos.
7. **Storyboard antes de animar:** ninguna animación completa empieza sin storyboard aprobado; sigue la skill `storyboard` (primero escrito, después preguntar si el visual es real o generado).

## Skills disponibles

- **Propios de Agency / SaaS (`.agents/skills/`):**
  - `agency-style-sales` — Estilo comercial sobrio (web/SaaS B2B) + 6 reglas de fondo a cámara.
  - `agency-screen-demo` — Grabaciones reales de webs/SaaS, auditorías antes/después y zooms limpios en UI.
- **Compartidos desde `..\_shared\skills\` (vía junctions, sin duplicar):**
  - Escritura y método SCRIPT: `humanizer`, `script-method`, `script-brief`, `script-hooks`, `script-structure`, `script-retention`, `script-proof`, `script-track`.
  - Producción y QA: `video-motion-graphics`, `video-pacing-edit`, `video-jury`.
  - Alcance: `video-variants` (con el master aprobado: variantes para Trial Reels en `episodes/<ep>/variants.csv`, miniaturas en `episodes/<ep>/thumbnails/`, referencias en `references/thumbnails/`, plantillas en `assets/thumbnail-templates/`).
