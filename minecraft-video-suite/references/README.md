# Referencias Visuales (`references/`)

Base visual real usada para fijar el sistema **v2 — Minecraft Native Motion** ([mc-animation-patterns.md](mc-animation-patterns.md)) y diseñar plantillas en **EffectCraft / FigCraft** dentro de `assets/hud-templates/`.

## Lenguaje de movimiento

- [cadencia-variable.md](cadencia-variable.md): cadencia por emoción y movimiento de cuerpo rígido inspirados en *Spider-Man: Into the Spider-Verse*, *The Lego Movie* y *The Lego Batman Movie*. Niveles, tabla de emociones, *brick blur* / *replacement*, recetas probadas por herramienta y fuentes.

## Referencias en video — `references/ccleaf/minecraft/` (`338` carpetas en `19` grupos, `2026-12-20`)

- **Organización por mecánica de *display* / animación** (`01-pop-up-items/` … `19-transitions-physics-fx/`, sin separar por `P0/P1`).
- **`index.json`:** índice maestro de las `338` entradas con rutas relativas actualizadas (`folder`, `category_group` y `files.*`).
- **Todas las `338` carpetas** (`<id>-<slug>/` y `variant-<id>-<slug>/`) tienen nombre descriptivo (`0` stubs), `preview.mp4`, `thumb.mp4` y **`customizacion.md`** (descripción, specs y tabla `Campo | Tipo | Valor por defecto`).
- **`266` carpetas** incluyen además **`template.json`** (`json_data` completo con parámetros, sliders, colores y toggles como `Toggle Short Form`, `Toggle Fog`, `Toggle Particles`).
- **Uso planificado:** guía de **display/mecánica de animación**, timing y campos editables para construir el sistema reutilizable en **HyperFrames** documentado en [docs/HYPERFRAMES-TEMPLATE-SYSTEM.md](../docs/HYPERFRAMES-TEMPLATE-SYSTEM.md) *(planificado, aún no implementado)*.

## Referencias guardadas — `ccLeaf` (`references/ccleaf/`)

| Archivo | Origen / URL | Fecha | Qué aporta al sistema base |
| :--- | :--- | :--- | :--- |
| [01-mcicons-vault.png](ccleaf/01-mcicons-vault.png) | `app.ccleaf.com/mcicons/minecraft-assets` | 2026-12-18 | Organización en 11 carpetas Minecraft y presentación de sprites pixel-art nítidos (`nearest-neighbor`) con alto contraste sobre fondo oscuro |
| [02-animations-minecraft-top.png](ccleaf/02-animations-minecraft-top.png) | `app.ccleaf.com/animations` (`Minecraft`) | 2026-12-18 | **B1** Bow Crafting (grilla **3×3 GUI biselado vanilla** `#8B8B8B`, título dorado con sombra dura, bow grande flotando), **A1** Deep Dark Echo Shard (fondo teal difuminado + pixel cyan + ítem inclinado), **A5** 3D Player Showcase (*corner brackets*), **C1** Mob vs Mob Clash (split vertical con marcador `7\|3`) |
| [03-animations-minecraft-grid.png](ccleaf/03-animations-minecraft-grid.png) | `app.ccleaf.com/animations` (`Minecraft`, scroll) | 2026-12-18 | **A4** Mob Stats Polaroid (foto inclinada + marco claro mate + stats flotando al lado), **D1** Ancient City Location Title (pixel cyan flotando **sin caja** + subtítulo espaciado), **C3** Gapple Counter (**cero caja**, manzana + `+64` flotando), **D2** Player Nametag (flecha roja curva + tag oscuro translúcido vanilla), **C2** Tier List madera/inventario |
| [04-editor-deep-dark-showcase.png](ccleaf/04-editor-deep-dark-showcase.png) | `app.ccleaf.com/animations/790/...` | 2026-12-18 | Animación *scramble/cipher* de 4 s sincronizada con pista de SFX dedicada (waveform al arranque) y controles separados (`Colors`, `Text`, `Media`, `Values`) |
| [05-animations-for-you.png](ccleaf/05-animations-for-you.png) | `app.ccleaf.com/animations` (`For you`) | 2026-12-18 | Referencias adicionales: plan en mapa 3 pasos, slots de objetivo (`BASE #10`), timer 3D, nametag con flecha roja y libro abierto de stats |

## Referencias pendientes — `@SpeedSilver`

Cuando se quiera alinear también el pacing/edición narrativa con `@SpeedSilver`, agrega 2–3 capturas propias aquí:

| Archivo | Video / URL | Timestamp | Qué observar (pacing, color, HUD, 3D, SFX) |
| :--- | :--- | :--- | :--- |
| [speedsilver-sword4000-style.md](speedsilver-sword4000-style.md) | 9 videos: SpeedSilver `s1ZCQMiXBhw` `KnlAF_djhdc` `eKKaWAHKvoU` `cc5ng3CCd5A` · Sword4000 `TS1A7gCl6eQ` `1IW-8X27IWk` `Vge-ohrqlW0` | Intros 0–30 s + barridos; 2ª pasada: 40 videos (metadatos, miniaturas, 37 transcripciones) y 9 completos | Tráilers 3D medidos, 31 patrones de MG con timestamps, plantillas de arranque, miniaturas por tipo y vistas, hooks por era, narración en off vs en vivo, corte respecto a la palabra, comedia verbal y visual, cortes y loudness medidos, cama musical, estructura del video largo |
| [speedsilver-sword4000/3d/](speedsilver-sword4000/3d/) | 22 frames de tráilers y renders (`ss-` SpeedSilver, `sw-` Sword4000) | En el nombre (`0m04s`) | Encuadre, luz, poses y rigs para `mc-blender-cinematic` |
| [speedsilver-sword4000/mg/](speedsilver-sword4000/mg/) | 47 frames de motion graphics (20 nuevos `ss-mg_*`) | En el nombre | Mapa, tarjetas colgadas, calendario, receta, roster, contador, botón Difficulty, tarjeta de evento, suscripción animada, sponsor en cuadro, subtítulos (`C6`, `C7`, `D6`, `D7`, `D9`, `D10`, `E1`–`E6`, `E10`–`E12`) |
| [speedsilver-sword4000/humor/](speedsilver-sword4000/humor/) | 4 frames de comedia visual | En el nombre | Viñeta extra en tarjeta, subtítulo de amenaza, reacción sin tratamiento |
| [speedsilver-sword4000/thumbs/](speedsilver-sword4000/thumbs/) | 12 miniaturas con vistas en el nombre + 3 mosaicos de los 40 videos | Año y vistas en el nombre | Tipos de miniatura y contraejemplos |
| [dimaxxing-style.md](dimaxxing-style.md) | @dimaxxing (66 videos, muestra de 10) y @dimaxxed (3) | Canal completo + intros 0–60 s | Miniaturas por tipo y vistas, fórmula de hook, 12 mecánicas de comedia verbal y 10 técnicas de comedia visual, cortes y palabras/min medidos, loudness y cama musical, censo de 231 temas, stack de mods de look y sonido |
| [dimaxxing/frames/](dimaxxing/frames/) · [dimaxxing/thumbs/](dimaxxing/thumbs/) | 44 frames (`dx-`, `dx-humor_`, `dxd-`) y 18 miniaturas | En el nombre | Zooms, GUI nativa, bingo, comentarios, tarjetas de capítulo; mosaicos de miniaturas por fecha |
| [voxlo-style.md](voxlo-style.md) | `@voxlo.mp4` — Reel `Dgn99T8TyYn` (*Time Only Moves When He's Here*, 2:42, 234K likes) | Completo (0–162 s) + contacto intro 0–30 s | **Estructuración de idea, guion, gags y premisas**: mecánica real de Minecraft (chunks/random ticks/logoff) narrada en 1ª persona por un aldeano niño; callbacks, humor seco, contraste cósmico-cotidiano y giro emocional |
| [skitlessq-style.md](skitlessq-style.md) | `@skitlessq` (`instagram.com/skitlessq`) — 5 Reels (`DfNTwTvRf1C` 3.2M, `Dd9QKeqzhhI` 2.2M, `DeUmXt4zBGv` 1.7M, `Dc3wHsTz-i5` 1.6M, `DgdPB6kROBC` 1.0M) | Completos (11–59 s) + contact sheets + grid | **Animación 3D corta de Minecraft (11–59 s)**: acting con ojos 2D planos sin boca, contrapicados cómicos, plano-contraplano rápido, impact flash blanco, caption pixel superior sin caja (con cuenta regresiva viva) y remate en seco |
| [daiazal-style.md](daiazal-style.md) | `@Daiazal` (31 largos públicos + 24 Shorts; muestra profunda de 9 largos + 4 Shorts + 280 comentarios top) | Catálogo completo + intros 0–60 s + tramos medios/outro + audio escuchado | **Reviews/ensayos largos de mods de terror y curiosos + Shorts animados (hasta 15.4M)**: silueta-host 2D contorno blanco, intros 2D/3D encargadas recicladas como Shorts, fórmula de miniatura diurna con flecha roja (med. `2.21M`), contraste con música retro alegre, alertas de audiencia (anti-MrBeast y rechazo a mods *vibecoded*/IA) |
| [daiazal/thumbs/](daiazal/thumbs/) · [daiazal/frames/](daiazal/frames/) | 3 mosaicos de miniaturas + 12 hojas de contacto de intros y Shorts + resumen de 280 comentarios | En el nombre | Evolución de miniaturas, las 3 firmas de intro (`GAMGAM5000_`, `ProjectAlpha22`, `raymondbackfall`) y gags visuales |
| [minecraft-official-trailers-style.md](minecraft-official-trailers-style.md) | 18 tráileres oficiales, de 1.14 a 26.3 y *Deep Freeze* ([hojas](minecraft-official-trailers/)) | Completos, un cuadro cada 2 o 3 s | **Look por defecto de los episodios nuevos**: luz por situación, niebla y dispersión, materiales, oclusión ambiental, fuentes que emiten, partículas y color, con medidas y las llamadas de `mc_look.py` |

Los frames son de videos de terceros: se usan solo como referencia local, están en `.gitignore` y no se copian a plantillas ni exports.

## Hooks propios y descomposición conceptual (otros nichos)

- **[hooks-swipe.md](hooks-swipe.md):** registro vivo de hooks propios medidos desde `episodes/retention-tracker.csv`.
- **Al añadir un referente de otro nicho** (no solo forma/FPS/LUFS), anota por qué funcionó su concepto en 5 campos:
  `| Referente | Concepto en 1 frase | Objetivo | Progresión | Incertidumbre | Payoff |`
