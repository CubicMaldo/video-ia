# AGENTS.md — Minecraft Video Suite

Reglas operativas para cualquier agente que trabaje en esta carpeta (Antigravity, Claude Code, Codex, OpenCode).

## Principios

1. **Cero harness propio.** No construyas `studio.py`, servidores web, colas SQLite ni motores de escenas en JS/React. Opera las herramientas reales mediante **MCPs**, guiado por **Skills** (`.agents/skills/`) y protegido por **Hooks/Scripts** (`tools/`).
2. **Cero suposiciones visuales + Impeccable Anti-Slop.** No inventes la paleta, tipografía, curvas ni estilo de HUD de `mc-style-speedsilver` sin revisar referencias reales en `references/`. Si faltan referencias, pídelas antes de diseñar plantillas definitivas. Cumple el piso único en [`..\_shared\IMPECCABLE-VIDEO-FLOOR.md`](../_shared/IMPECCABLE-VIDEO-FLOOR.md) (sin *kicker/eyebrow*, sin halos offset 0, sin emojis como íconos, sin tarjetas anidadas, contraste ≥ 4.5:1 / 3:1, memoria ≤ 4 elementos, salida más rápida que entrada); el brief y `references/` ganan en estética pixel/sombras duras Minecraft, excepto en los *bans*.
3. **No uses Adobe pirateado ni texto-a-3D genérico.**
   - Stack visual oficial: **Blender 4.5** (`mcp-for-blender`) + **ArtCraft** (`EffectCraft`, `FigCraft`, `FilmCraft`).
   - Para 3D de Minecraft usa mundos/chunks reales (`Mineways` + `MCPrep`) y **rigs planos sin expresiones faciales (`Simple Rig`, estilo tráiler)** — nunca mallas por "texto a 3D" ni `Player FancyFeet` con caras articuladas (ver `.agents/skills/mc-blender-cinematic/SKILL.md`).
4. **Audio primero.** La voz limpia (propia o TTS) y sus timestamps marcan el ritmo de cortes, HUDs y cinemáticas.
5. **Backup antes de mutar escenas.** Antes de cambios destructivos vía MCP en un `.blend` o proyecto de ArtCraft, ejecuta `tools/backup-scene.ps1 -Path <archivo>`.
6. **QA con evidencia antes de entregar.** Todo export pasa por `tools/qa-export.ps1` y revisión con el skill `mc-video-jury` (contact sheet + niveles LUFS/True Peak + hook de los primeros 30 s).

7. **Ahorro de tokens en render/QA.** No leas frame por frame: inspecciona 1–2 frames clave por plano, renderiza en segundo plano y sigue el progreso contando archivos. La revisión de tramos del MP4 se hace en **Antigravity** (Gemini lee video de forma nativa); Claude Code usa solo frames clave y `contact-sheet.jpg`.
8. **Sound design en slow-mo.** En speed-ramp, freeze-frame o slow-mo, baja el pitch de los SFX y no encimes varias explosiones o impactos en el clímax (feedback del piloto `test-01-mc`, 2026-12-18).
9. **Estándar de acabado v3 en plantillas HUD.** Prohibido entregar plantillas planas (rectángulos sólidos + texto duplicado). Toda plantilla en `assets/hud-templates/` debe pasar el checklist GPU de `assets/hud-templates/README.md` y `references/mc-animation-patterns.md` (vara visual: `A1`, `B1`, `C1` v3) e inspeccionarse visualmente en `preview_on_scene.png` antes de darla por lista.
10. **Dirección de arquitectura de plantillas (planificado, aún no implementado).** El sistema objetivo usa **HyperFrames** (HTML+CSS+GSAP + `catalog.json`) como motor principal de plantillas parametrizables seleccionables por contexto, y reserva **EffectCraft** para momentos clave a medida cuando ninguna plantilla cubra el beat. Ver [docs/HYPERFRAMES-TEMPLATE-SYSTEM.md](docs/HYPERFRAMES-TEMPLATE-SYSTEM.md) y los metadatos de personalización en `references/ccleaf/minecraft/*/customizacion.md` + `template.json`.
10. **Montaje snappy con solape (feedback de `test-02-mc`, 2026-12-19).** Los overlays se pueden y conviene solaparlos: el siguiente entra por una pista superior antes de que acabe el anterior, y un gráfico puede cruzar el corte de plano y salir (desplazamiento + fade) sobre el siguiente. Evita gráficos quietos: añade una deriva lenta. La tarjeta final va grande (hazla grande en la plantilla, no escalando el render). Exporta cada overlay con cola de sobra para poder alargarlo en el montaje.
11. **Storyboard antes de animar:** ninguna animación completa empieza sin storyboard aprobado; sigue la skill `storyboard` (primero escrito, después preguntar si el visual es real o generado).
12. **Cadencia variable por emoción (referencia *Into the Spider-Verse*).** Personajes, mobs y sprites protagonistas se animan con poses sostenidas (`C2` por defecto) y cambian de cadencia según su emoción o momento. Cámara, texto y mundo van a los FPS del proyecto. Las entidades con cadencia no llevan *motion blur*, *frame blending* ni *optical flow*, aunque una skill compartida lo sugiera. Norma completa y recetas: [references/cadencia-variable.md](references/cadencia-variable.md). El storyboard indica la cadencia y su motivo.

## Skills disponibles

- **Propios de Minecraft (`.agents/skills/`):**
  - `mc-style-speedsilver` — Dirección creativa, estructura de retención y lenguaje visual.
  - `mc-blender-cinematic` — Escenas 3D de Minecraft en Blender 4.5 vía `mcp-for-blender`.
  - `mc-diorama-intro` — Intros/segmentos explicativos en diorama 2.5D (3D lateral + sprites HyperFrames), referencia Cri2Green en `references/diorama-cri2green/`.
  - `mc-flashback-cinematic` — Técnicas de rodaje y grabación autónoma en la instancia real de Minecraft con Flashback (block overrides, hide entities, mirada de mobs, skins en post, aspect ratios, export queue y audio en timeline).
- **Compartidos desde `..\_shared\skills\` (vía junctions, sin duplicar):**
  - Escritura y método SCRIPT: `humanizer`, `script-method` → `script-brief` → `script-hooks` → `script-structure` → `script-retention` → `script-proof` → `script-track`.
  - Producción y QA: `video-motion-graphics` (FigCraft/EffectCraft en vivo), `video-pacing-edit` (FilmCraft en vivo) y `video-jury` (`qa-export.ps1`).
  - Alcance: `video-variants` (con el master aprobado: variantes para Trial Reels en `episodes/<ep>/variants.csv`, miniaturas en `episodes/<ep>/thumbnails/`, referencias en `references/thumbnails/`, plantillas en `assets/thumbnail-templates/`).
- Método SCRIPT (guion): `mc-script-method` (orquestador) → `mc-script-brief` → `mc-script-hooks` → `mc-script-structure` → `mc-script-retention` → `mc-script-proof` → `mc-script-track`.

## Herramientas clave

- `tools/check-env.ps1` — Verifica binarios, MCPs, addons de Blender y referencias.
- `tools/qa-export.ps1` — Valida specs técnicos, loudness (`loudnorm`/`ebur128`), silencios, frames negros y genera `contact-sheet.jpg`.
- `tools/colab-render.ps1` — Renderiza un `.blend` en una GPU de Google Colab (ver [docs/COLAB.md](docs/COLAB.md)).
- `tools/backup-scene.ps1` — Copia rápida con timestamp en `_backups/` junto al archivo o en la carpeta indicada.
- Inventario completo y estado real en [docs/TOOLS.md](docs/TOOLS.md).

## Límites de carpeta

- Las salidas pesadas (`*.mp4`, `*.mov`, `*.mkv`, `*.wav`, secuencias PNG, `*.blend1`, `qa/contact-sheet.jpg`) están en `.gitignore`.
- No mezcles proyectos de otros clientes ni reintroduzcas código de `studio-motor-video` o `Artcraft/studio.py`.
