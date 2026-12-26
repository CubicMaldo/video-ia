# AGENTS.md — Minecraft Video Suite

Reglas operativas para cualquier agente que trabaje en esta carpeta (Antigravity, Claude Code, Codex, OpenCode).

## Cómo se trabaja un video

**Todo episodio sigue el [flujo común](../_shared/WORKFLOW.md) y lo propio de Minecraft en [docs/WORKFLOW.md](docs/WORKFLOW.md), con `episodes/test-1.0-mc` como modelo.** Lee los dos antes de empezar o continuar uno. Lo esencial:

- Una etapa a la vez, con entrega y espera de aprobación: historia, boceto animado, lámina, borrador de animación, lámina final, sonidos (de Minecraft y externos, juntos), voz y montaje. Los cambios se piden en una sola lista por versión.
- **Sencillo mientras se crea, máximo al aprobar (usuario, 2026-12-24).** Lámina y borrador van con visuales sencillos hasta cerrar planos, gags y animación. Aprobado el borrador, proponer `lamina-final`. Aprobada esa, `colab` renderiza en segundo plano mientras se edita y se hacen los sonidos.
- Se edita con el borrador aprobado: va limpio al timeline de FilmCraft, y ahí se añaden como clips sueltos primero los sonidos, después la voz y al final los subtítulos. Los cortes del usuario mandan. El render final de Colab lo sustituye con el mismo nombre al terminar la edición.
- Un episodio no se hace entero en una sola conversación: la sesión principal abre una subsesión por bloque (historia, storyboard, animación, sonido, montaje y render). Ver «Sesiones» en el flujo común.
- Para no gastar de más sin bajar la calidad: piezas del catálogo y un comando por revisión.
- El trabajo termina en el timeline, guardado. No se exporta hasta que el usuario lo pida.
- `../_shared/tools/check_scene.py` antes de enseñar un borrador; `voice-clean.py` antes de usar una voz.
- Una corrección del usuario que pueda repetirse se añade a `docs/WORKFLOW.md` (o al flujo común si vale para cualquier canal) y, si se puede comprobar, a la herramienta que toque.

## Principios

1. **Cero harness propio.** No construyas `studio.py`, servidores web, colas SQLite ni motores de escenas en JS/React. Opera las herramientas reales mediante **MCPs**, guiado por **Skills** (`.agents/skills/`) y protegido por **Hooks/Scripts** (`tools/`).
2. **Cero suposiciones visuales + Impeccable Anti-Slop.** No inventes la paleta, tipografía, curvas ni estilo de HUD de `mc-style-speedsilver` sin revisar referencias reales en `references/`. Si faltan referencias, pídelas antes de diseñar plantillas definitivas. Cumple el piso único en [`..\_shared\IMPECCABLE-VIDEO-FLOOR.md`](../_shared/IMPECCABLE-VIDEO-FLOOR.md) (sin *kicker/eyebrow*, sin halos offset 0, sin emojis como íconos, sin tarjetas anidadas, contraste ≥ 4.5:1 / 3:1, memoria ≤ 4 elementos, salida más rápida que entrada); el brief y `references/` ganan en estética pixel/sombras duras Minecraft, excepto en los *bans*.
3. **No uses Adobe pirateado ni texto-a-3D genérico.**
   - Stack visual oficial: **Blender 4.5** (`mcp-for-blender`) + **ArtCraft** (`EffectCraft`, `FigCraft`, `FilmCraft`).
   - Para 3D de Minecraft usa mundos reales: el terreno se recorta de una copia del save con `tools/blender/mc_world.py`, que también lee bloques de mods (`Mineways` y `MCPrep` quedan como alternativa), y **rigs planos (`Simple Rig`, estilo tráiler)**. **Permitido:** expresiones 2D planas en textura con `face()` (solo ojos y cejas, boca fija; ver `docs/PIEZAS.md`). **Prohibido:** caras en malla, `Player FancyFeet` y mallas por "texto a 3D" (ver `.agents/skills/mc-blender-cinematic/SKILL.md`).
4. **La voz marca el ritmo, pero no frena la animación.** Con voz limpia, sus tiempos mandan en cortes y HUDs. Si la definitiva va a cambiar, se anima con los tiempos del storyboard y se ajusta en el montaje.
5. **Backup antes de mutar escenas.** Antes de cambios destructivos vía MCP en un `.blend` o proyecto de ArtCraft, ejecuta `tools/backup-scene.ps1 -Path <archivo>`.
6. **QA con evidencia antes de entregar.** Todo export pasa por `tools/qa-export.ps1` y revisión con el skill `video-jury` (contact sheet + niveles LUFS/True Peak + hook de los primeros 30 s).

7. **Ahorro de tokens en render/QA.** No leas frame por frame: inspecciona 1–2 frames clave por plano, renderiza en segundo plano y sigue el progreso contando archivos. La revisión de tramos del MP4 se hace en **Antigravity** (Gemini lee video de forma nativa); Claude Code usa solo frames clave y `contact-sheet.jpg`.
8. **Sound design en slow-mo.** En speed-ramp, freeze-frame o slow-mo, baja el pitch de los SFX y no encimes varias explosiones o impactos en el clímax (feedback del piloto `test-01-mc`, 2026-12-18).
9. **Estándar de acabado v3 en plantillas HUD.** Prohibido entregar plantillas planas (rectángulos sólidos + texto duplicado). Toda plantilla en `assets/hud-templates/` debe pasar el checklist GPU de `assets/hud-templates/README.md` y `references/mc-animation-patterns.md` (vara visual: `A1`, `B1`, `C1` v3) e inspeccionarse visualmente en `preview_on_scene.png` antes de darla por lista.
10. **Plantillas HUD activas:** hoy mandan EffectCraft (`.ectemplate` en `assets/hud-templates/`) y los rótulos de `montaje.py`; la migración futura a HyperFrames está archivada en backlog ([docs/HYPERFRAMES-TEMPLATE-SYSTEM.md](docs/HYPERFRAMES-TEMPLATE-SYSTEM.md), no bloquea producción).
11. **Montaje snappy con solape (feedback de `test-02-mc`, 2026-12-19).** Los overlays se pueden y conviene solaparlos: el siguiente entra por una pista superior antes de que acabe el anterior, y un gráfico puede cruzar el corte de plano y salir (desplazamiento + fade) sobre el siguiente. Evita gráficos quietos: añade una deriva lenta. La tarjeta final va grande (hazla grande en la plantilla, no escalando el render). Exporta cada overlay con cola de sobra para poder alargarlo en el montaje.
12. **Storyboard antes de animar:** ninguna animación completa empieza sin storyboard aprobado; sigue la skill `storyboard` (primero escrito, después el boceto animado y al final la lámina, real o generada).
13. **Cadencia variable por emoción y cuerpo rígido (referencias *Into the Spider-Verse*, *The Lego Movie* y *The Lego Batman Movie*).** Personajes, mobs y sprites protagonistas se animan con poses sostenidas (`C2` por defecto), sin *squash & stretch* orgánico, y cambian de cadencia según su emoción o momento. Cámara, texto y mundo van a los FPS del proyecto. Las entidades con cadencia no llevan *motion blur*, *frame blending* ni *optical flow*, aunque una skill compartida lo sugiera (para velocidad, usar *brick blur* / *replacement*). Norma completa y recetas: [references/cadencia-variable.md](references/cadencia-variable.md). El storyboard indica la cadencia y su motivo.
14. **Partículas del juego, planas y todas iguales (usuario, 2026-12-23 y 24).** Toda partícula es una textura del juego o del mod que mira a la cámara, sin volumen ni giro, y todas comparten tamaño de píxel: `burst` y las motas de `tools/blender/mc_look.py`, y `particula` de `mc_particulas.py` con `size=.125` para 8 píxeles. No uses los cubitos de `mc_episode.burst`, `chips` ni `bits` en episodios nuevos.
15. **El juego y el mod son la fuente.** Texturas, líquidos, cielos, posturas de mobs y apariciones se leen del `.jar`, de sus clases y del pack de texturas antes de animarlos. Cómo hacerlo: «Mundos y mods reales» en [docs/WORKFLOW.md](docs/WORKFLOW.md).
16. **Una referencia del usuario se sigue al detalle.** Un recuadro es el encuadre exacto y una imagen de una pose se copia pieza por pieza. Ver «Correcciones con imagen» en el mismo documento.
17. **Look de tráiler oficial en todo episodio nuevo (usuario, 2026-12-24).** Luz de lado con sombra de color, niebla con profundidad en todos los planos, fuentes que emiten luz de verdad, oclusión ambiental y color por situación: `K.activa({plano: situación})` de `tools/blender/mc_look.py`. Los episodios ya aprobados no se tocan. Valores y qué evitar: [references/minecraft-official-trailers-style.md](references/minecraft-official-trailers-style.md).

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

## Herramientas clave

- `tools/check-env.ps1` — Verifica binarios, MCPs, addons de Blender y referencias.
- `tools/qa-export.ps1` — Valida specs técnicos, loudness (`loudnorm`/`ebur128`), silencios, frames negros y genera `contact-sheet.jpg`.
- `tools/colab-render.ps1` — Renderiza un `.blend` en una GPU de Google Colab (ver [docs/COLAB.md](docs/COLAB.md)). Antes pasa `check_scene.py`.
- **[docs/PIEZAS.md](docs/PIEZAS.md)** — Catálogo de gestos, cámara, lugares y sonidos aprobados. Míralo antes de escribir una animación.
- `tools/mc_shots.py` — Construye, revisa y renderiza boceto, lámina, borrador, lámina final, render en Colab y video limpio; repite solo los cuadros que cambiaron.
- `tools/blender/mc_*.py` — Librería de Blender: `mc_lib` (materiales, personajes, cielo), `mc_sets` (lugares), `mc_moves` (gestos y cámara), `mc_faces` (caras 2D), `mc_particulas` (partículas planas), `mc_world` (terreno de un save), `mc_mobs` (mobs de mods y armadura), `mc_sift` (The Sift), `mc_look` (look de tráiler por plano), `mc_episode` (andamio y render).
- `../_shared/tools/check_scene.py` — Detecta bloques que se encogen, codos doblados, cámara a saltos o detenida, *motion blur*, personajes metidos en paredes, puertas o bloques, pies que resbalan, piezas que parpadean o a las que les falta una cara, partículas cortadas y arranques en falso. Ningún AVISO se entrega sin mirar: ver «Antes de enseñar un borrador» en `docs/WORKFLOW.md`. Se prueba con `../_shared/tools/test_check_scene.py`.
- `../_shared/tools/export-timeline.ps1` — Exporta el proyecto de FilmCraft para YouTube, con master y QA. Solo cuando el usuario lo pide.
- `tools/mc_sfx.py` — Capas de sonido del juego y externa, por cuadro y con recetas (motor en `../_shared/tools/sfx_mix.py`).
- `../_shared/tools/montaje.py` — Crea el proyecto de FilmCraft con render y voz, y al repetirlo añade sonidos y subtítulos en clips sueltos, siguiendo los cortes del usuario. Solo rellena pistas vacías.
- `../_shared/tools/voice-clean.py` — Silencia respiraciones de la voz sin mover los tiempos.
- `tools/mc-assets.ps1` — Busca (`-Find <regex>`) y extrae (`-Get <regex> -Out <dir>`) texturas y sonidos vanilla de tu Minecraft en Prism. Texturas escaladas con vecino más cercano (`-Scale`, def. 16); sonidos por ruta o evento (`entity.creeper.primed`), `-ToWav` con ffmpeg.
- `tools/fetch-ccleaf.ps1` — Referencias de plantillas ccLeaf (vídeo + qué es customizable) a `references/ccleaf/minecraft/`.
- `tools/backup-scene.ps1` — Copia rápida con timestamp en `_backups/` junto al archivo o en la carpeta indicada.
- Inventario completo y estado real en [docs/TOOLS.md](docs/TOOLS.md).

## Límites de carpeta

- Las salidas pesadas (`*.mp4`, `*.mov`, `*.mkv`, `*.wav`, secuencias PNG, `*.blend1`, `qa/contact-sheet.jpg`) están en `.gitignore`.
- No mezcles proyectos de otros clientes ni reintroduzcas código de `studio-motor-video` o `Artcraft/studio.py`.
