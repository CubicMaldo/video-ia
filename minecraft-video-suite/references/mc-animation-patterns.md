# Catálogo de Patrones de Animación — Minecraft Motion Graphics

> **Origen:** Estudio visual de solo lectura sobre `app.ccleaf.com/animations` y `app.ccleaf.com/mcicons/minecraft-assets` (2026-12-18).
> **Regla:** Este documento recoge únicamente **estructura, jerarquía, ritmo y coreografía de movimiento** como referencia para construir **plantillas propias** en `assets/hud-templates/` con **FigCraft + EffectCraft + FilmCraft**. No almacena ni copia plantillas propietarias, código fuente ni exports de terceros.

---

## 1. Sistema Base v2 — Minecraft Native Motion

Reemplaza el sistema v1 (oscuro/táctico tipo dashboard SaaS descartado). Basado directamente en las **5 capturas de referencia** guardadas en [references/ccleaf/](ccleaf/) y adaptado con fuentes OFL reales instaladas en `assets/fonts/`:

| Token | Valor / Recurso real | Uso |
| :--- | :--- | :--- |
| **Tipografía Display** | **`Silkscreen Bold`** (`assets/fonts/Silkscreen-Bold.ttf`) | Titulares pixel nítidos (`ECHO SHARD`, `BOW`, `ANCIENT CITY`, `+64`), siempre con **sombra dura desplazada** (`+4/+6px`) estilo Minecraft |
| **Tipografía Sub / Badge** | **`Silkscreen Regular`** + **`VT323`** / **`JetBrains Mono`** | Subtítulos espaciados, tags de rareza, líneas de stats y nametags |
| **Regla de cajas (anti-dashboard)** | **Sin caja pesada por defecto** | `C3` counter, `D1` location title y `D2` nametag flotan **directo sobre el gameplay**. Solo llevan contenedor los formatos que lo exigen por lenguaje de juego (`B1` GUI biselado vanilla, `A4` marco polaroid claro, `D2` pill translúcido vanilla 55%) |
| **GUI Vanilla Minecraft (B1)** | Relleno `#8B8B8B` · bisel luz `#C6C6C6`/`#FFFFFF` (inf/der) · bisel sombra `#373737` (sup/izq) | Slots de mesa de crafteo 3×3 e inventario reconocibles al instante |
| **Polaroid (A4)** | Marco mate claro `#F4F4F5` inclinado (`-4°`), stats flotando **fuera** de la tarjeta | Contraste alto contra fondos oscuros de gameplay o cueva |
| **Nametag Vanilla (D2)** | Negro `#000000` al `55%` alfa, sin borde, flecha roja sólida `#FF2A2A` | Fiel al nametag real dentro de Minecraft |
| **Paletas temáticas** | **Deep Dark:** `#45F3FF` (sombra `#073138`, backdrop `#061C22`) · **Crafting/Gold:** `#FFD84D` (sombra `#3B2800`, backdrop `#0F1C26`) · **Counter/Gold:** `#FFE066` · **Danger/Alert:** `#FF3B3B` · **White MC:** `#FFFFFF` (sombra `#1B1B1B`) | Color con intención de bioma/mecánica; **cero gradientes violetas ni glow neón genérico** |
| **Sprites / Media** | `RGBA` real reescalado con **`Image.NEAREST`** (sin cajas negras ni blur) | Ítems/bloques desde Minecraft Java local o `MCPrep` / renders Blender, flotando inclinados con sombra proyectada |
| **Cadencia de movimiento** | `C2` por defecto en sprites y personajes; de `C1` a `C6` según la emoción. Texto, cifras y paneles en todos los fotogramas | Norma completa en [cadencia-variable.md](cadencia-variable.md) |
| **Regla slow-mo / SFX** | Bajar pitch del SFX en speed-ramp/freeze y no encimar explosiones | Cumple regla #8 de `AGENTS.md` |

---

## 2. Contrato de Parámetros para Plantillas Futuras

Cada plantilla en `assets/hud-templates/<slug>/` debe separar **layout** (FigCraft) de **animación** (EffectCraft) y exponer 4 grupos de parámetros editables:

1. **`Text`:** titular, subtítulo, badge, etiquetas numéricas.
2. **`Colors`:** un color de acento semántico + fondo/opacidad del backdrop.
3. **`Media`:** sprite PNG/WEBP (`nearest-neighbor`), render Blender o frame de gameplay desenfocado.
4. **`Values`:** duración (por defecto `2.5–4.0s`), contador/progreso, seed/velocidad del *scramble*.

---

## 3. Catálogo de Patrones por Familia

### Familia A — Showcases de Ítems, Armas y Mobs

| ID | Nombre del patrón | Duración | Composición / Layout | Coreografía / Easing | Cue de SFX (`assets/sfx/ui/`) | Uso ideal |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `A1` | **Item Showcase (Scramble 4s)** | `4.0s` | Split 16:9: izquierda titular + subtítulo itálica espaciada; derecha sprite pixel-art grande inclinado sobre backdrop de juego desenfocado y oscurecido. | `0.0–0.8s`: *scramble/cipher* de caracteres de izq. a der. + escala suave del ítem (`0.88 → 1.0`). `0.8–3.6s`: flotación vertical lenta y rotación mínima. `3.6–4.0s`: corte seco o salida con fade/desplazamiento corto. | `glitch_001.wav` al iniciar el *decode* + `open_001.wav` suave al fijar | Revelar ítem raro, loot clave o herramienta protagonista |
| `A2` | **Item Pop-Up rápido (2D→3D)** | `1.5–2.2s` | Sprite centrado o en tercio lateral sin tarjeta pesada; etiqueta breve debajo. | Pop con overshoot controlado (`cubic-bezier(0.22, 1, 0.36, 1)`) y ligero giro de eje Y si es 3D. | `pop-up-sound_0d031aa2.mp3` o `drop_001.wav` | Menciones rápidas durante narración ágil |
| `A3` | **Weapon / Ability Info Card** | `3.5–4.5s` | Tarjeta carbón `#141517` con borde fino de acento, header con badge de rareza/daño, sprite protagonista y 2–3 filas mono de estadísticas. | Entrada vertical escalonada (`stagger` 60–90ms): marco → badge → título → stats. | `open_001.wav` + `tick_001.wav` en filas | Armas custom, encantamientos, mods o SMPs |
| `A4` | **Mob Stats Polaroid** | `3.5–5.0s` | Marco tipo polaroid ligeramente inclinado (`-2°` a `+2°`), render/sprite del mob arriba y 3 líneas mono abajo (p. ej. `500 HP`, `30 DMG`, `SOUND`). | Caída/giro suave con amortiguación; líneas de stats aparecen secuenciales. | `drop_002.wav` + `click_002.wav` | Presentar amenazas (Warden, mobs modded, bosses) |
| `A5` | **3D Player / Team Showcase** | `3.0–5.0s` | Encuadre 3D (render Blender + `MCPrep`) con *corner brackets* en "L" (`2px` ámbar o esmeralda) y contador superior derecho (`4/5`). | Zoom-in lento de cámara o parallax leve; brackets se dibujan en las 4 esquinas en `0.3s`. | `maximize_001.wav` | Intro de equipos, facciones o jugadores en reto |

### Familia B — Crafting, Inventario y Loot

| ID | Nombre del patrón | Duración | Composición / Layout | Coreografía / Easing | Cue de SFX (`assets/sfx/ui/`) | Uso ideal |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `B1` | **Crafting Recipe 3×3 Card** | `3.5–4.5s` | Tarjeta oscura con badge superior de rareza/efecto, título arriba, grilla **3×3** a la izquierda, flecha y sprite resultante grande a la derecha. | Ingredientes caen en secuencia rápida (40–60ms por slot) → destello plano de confirmación → aparece resultado. | `click_001.wav` (slots) + `notification-sound_63ef9260.mp3` (resultado) | Explicar recetas nuevas o crafteos críticos |
| `B2` | **Dungeon Loot / Inventory Popup** | `2.5–3.5s` | Franja o mini-ventana estilo inventario oscuro con 3–6 slots de sprites pixel-art y etiqueta numérica (`×12`). | Aparición tipo cascada izquierda→derecha con leve escala (`0.9 → 1.0`). | `opening-pop-up-wav_6b6bb0c1.mp3` + `drop_001.wav` | Resúmenes rápidos de botín o materiales recolectados |

### Familia C — HUDs, Contadores, Rankings y Progreso

| ID | Nombre del patrón | Duración | Composición / Layout | Coreografía / Easing | Cue de SFX (`assets/sfx/ui/`) | Uso ideal |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `C1` | **Mob vs Mob Clash Score** | `3.0–4.0s` | Pantalla dividida verticalmente (2 tonos planos de alto contraste sobre gameplay oscuro), mob a cada lado y marcador grande centrado (`7 \| 3`). | Las mitades entran opuestas desde bordes → golpe seco al chocar → contador incrementa al valor final. | `switch_001.wav` + golpe en `impacts/` (cuando exista librería) | Duelos, comparativas o rondas de torneo |
| `C2` | **Tier List Ranking (S–F)** | `5.0–8.0s` | Filas horizontales `S / A / B / C / D / F` con badge sólido plano a la izquierda (sin neón) y slots de ítems pixel-art en cada fila. | Cada ítem entra desde bandeja inferior hacia su fila; el resto atenúa ligeramente opacidad mientras se comenta uno. | `click_003.wav` / `drop_001.wav` | Rankings de comida, armas, biomas o actualizaciones |
| `C3` | **Item Counter Overlay** | Persistente / `2.0s+` | Sprite pequeño (`48–64px`) + número tabular (`+64` o `12/64`) en esquina segura (padding `32px`), sin caja pesada o con pill `#141517`. | Cada incremento dispara micro-escala (`1.0 → 1.18 → 1.0` en `140ms`). | `tick_001.wav` o `stopwatch-tick_earshot.wav` | Trackeo en retos (*100 Days*, *Speedruns*, farm) |
| `C4` | **Progress / XP Bar** | `2.0–4.0s` | Barra horizontal delgada con marcas de paso, etiqueta mono a la izquierda y porcentaje/nivel tabular a la derecha. | Relleno animado con `ease-out` y corte limpio en meta. | `media-game-fx-short-uplifting_8ab5d173.mp3` al completar | Progreso de reto, peso de armadura o metas por fase |
| `C5` | **Rule Toggle Switch (ON/OFF)** | `1.8–2.5s` | Píldora minimal `#141517` con etiqueta corta (`PVP`, `HARDCORE`, `NO HEAL`) e indicador de estado (esmeralda / alerta). | Deslizamiento del thumb en `180ms` con leve rebote. | `switch_001.wav` (o `error_001.wav` para OFF/prohibido) | Establecer o cambiar reglas del reto en pantalla |

### Familia D — Títulos, Callouts, Mapas y Listas

| ID | Nombre del patrón | Duración | Composición / Layout | Coreografía / Easing | Cue de SFX (`assets/sfx/ui/`) | Uso ideal |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `D1` | **Location / Biome Title** | `2.5–3.5s` | Titular centrado en `BarlowCondensed-ExtraBold` mayúsculas (p. ej. `ANCIENT CITY`) + subtítulo fino en `JetBrainsMono` con *tracking* abierto (`ESCAPE THE WARDEN`). | *Letter-spacing* / *opacity* suave en `0.35s` con sutil línea divisoria horizontal que se expande desde el centro. | `open_001.wav` o ambiente | Cambios de bioma, capítulo o acto |
| `D2` | **Player Nametag Callout** | `1.5–2.5s` | Nametag translúcido oscuro (`#0B0C0E` 75% opacidad) + flecha roja limpia apuntando al objetivo en gameplay. | Trazado de la flecha (`trim path` `0 → 100%` en `0.25s`) seguido del fade-in del nametag. | `click_002.wav` | Señalar jugadores, pistas o detalles ocultos en clips |
| `D3` | **Tilted Map / Screenshot Caption** | `3.5–5.0s` | Imagen o mapa inclinado en perspectiva suave (`rotateX`/`rotateY` ligero, sombra paralela oscura) con caption mono debajo. | Entra desde abajo con rotación suave a ángulo de lectura; ligero *Ken Burns* durante la lectura. | `open_001.wav` / `close_001.wav` | Mostrar capturas de referencia, videos previos o mapas tácticos |
| `D4` | **Objective / Scroll List** | `3.0–6.0s` | Lista compacta numerada en lateral izquierdo o inferior, 3–5 ítems cortos, highlight solo en la línea activa. | Entrada secuencial; la línea activa se desplaza `6px` a la derecha y sube contraste mientras las otras bajan a 55%. | `tick_001.wav` por cambio de ítem | Ensayos, listas de problemas, objetivos del episodio |
| `D5` | **Chapter / Episode Calendar** | `3.0–4.5s` | Grilla compacta de días/episodios tipo slots de inventario con ítems clave marcados por día. | Marcado del día actual con borde sólido de acento + micro-escala. | `stopwatch-tick_earshot.wav` + `click_001.wav` | Series episódicas, retos por días |

### Familia E — Patrones observados en @SpeedSilver y @Sword4000

Origen: [speedsilver-sword4000-style.md](speedsilver-sword4000-style.md) (9 videos, frames a 360p, sin audio). Se suman a `D6`, `D7` y `C6`, que extienden las familias C y D.

| ID | Nombre del patrón | Duración | Composición / Layout | Coreografía / Easing | Cue de SFX (`assets/sfx/ui/`) | Uso ideal |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `C6` | **Leaderboard / Team Roster** | `3.0–5.0s` | Panel gris GUI (`#C6C6C6`, bisel) o tablero de madera. Filas de color plano con cabezas de jugador y puntuación mono; título arriba (`WINS`, `TEAM 12`). | Filas entran en cascada (`stagger` 60–90ms). Corte seco de entrada y salida. | `open_001.wav` + `tick_001.wav` por fila | Rankings, equipos, resultados de ronda |
| `D6` | **Hanging Card (regla / clase / mob)** | `5.0–7.0s` por tarjeta | Tablero de madera. Cartel de papel colgado con 2 cadenas, ilustración o render 3D arriba, nombre en cinta verde o texto corto (`FARMER`, `NO KILLING`) y fila de 4–5 iconos debajo. | Se desliza en bloque (3 tarjetas a la vez) o una por una, saliendo la anterior. Leve balanceo al llegar. | `drop_002.wav` + `click_002.wav` | Reglas del reto, clases, facciones |
| `D7` | **Map on Wood** | `3.0–6.0s` | Plano cenital: mapa de papel sobre mesa de madera, con o sin pines de jugador. | Zoom lento o mapa que se desenrolla (esquina doblada que se abre). Se reutiliza para actualizar posiciones. | `open_001.wav` | Situar al espectador tras el tráiler, mostrar zonas y movimientos |
| `E1` | **Blur Mode (gameplay desenfocado + gráfico)** | `1.0–2.5s` | Gameplay desenfocado y oscurecido al ~50%. Gráfico centrado (ítem, estructura con timer, texto de sistema como `Difficulty: Normal`). | Corte seco de entrada. El gráfico aparece con escala `0.9 → 1.0`. Corte seco de salida. | `pop-up-sound_0d031aa2.mp3` | Menciones rápidas de ítem, portal, evento o aviso de sistema |
| `E2` | **Transformation Cut** | `~1.0s` | Cuñas radiales blanco/negro desde el centro de la pantalla sobre la vista del jugador. | Las cuñas se abren y rotan 0.2 s, se cierran y se revela el nuevo estado. | `glitch_001.wav` (bajar pitch en slow-mo, regla #8 de `AGENTS.md`) | Cambio de mob, fase, estado o dimensión |
| `E3` | **Day Lower Third** | Persistente | Esquina inferior izquierda, `DAY N` o `DAY N-M` en blanco bold con sombra, sin caja. | Cambia con micro-escala `1.0 → 1.1 → 1.0` en `140ms`. | `tick_001.wav` | Retos por días, series con progreso |
| `E4` | **Word-by-Word Title** | `3.0–4.0s` | Texto centrado blanco sobre negro con fuente estilo Minecraft; la palabra clave en arcoíris o acento. | Una palabra por beat (`M` → `Minecraft` → `Recipes` → `Random`). Corte a la escena. | `click_001.wav` por palabra | Título del reto después de un hook de gameplay |
| `E5` | **Player Counter N → M** | `1.0–2.0s` | Número blanco bold con sombra sobre escena 3D o multitud de gameplay. | Conteo rápido hasta el valor final (`97 → 100`, `828 → 1,000`). Se mantiene 0.5 s. | `tick_001.wav` repetido y `maximize_001.wav` al fijar | Cierre del tráiler, caída de población |
| `E6` | **Recipe + Tooltip** | `3.0–4.0s` | Receta 3×3 sobre gris GUI, sin tarjeta decorativa. Al final, ítem con tooltip morado/amarillo estilo Minecraft con su descripción. | Ingredientes entran slot a slot, ✓, resultado y tooltip. Extiende `B1`. | `click_001.wav` + `notification-sound_63ef9260.mp3` | Ítem clave del reto |

**Reglas que comparten estos patrones** (observadas en ambos canales): cambian el modo visual en lugar de flotar sobre el gameplay, entran y salen en corte seco y se animan por dentro.

---

## 4. Prioridad sugerida para el primer lote de templates

Cuando indiques crear los archivos reales en `assets/hud-templates/`:

1. **`A1` Item Showcase (Scramble 4s)** — el más versátil para hooks y revelaciones.
2. **`B1` Crafting Recipe 3×3 Card** — sello distintivo de videos de Minecraft.
3. **`C3` Item Counter Overlay** — útil en casi cualquier reto o progresión.
4. **`D1` Location / Biome Title** — separa capítulos y cambia ritmo sin saturar.
5. **`A4` Mob Stats Polaroid** — ideal para presentar enemigos/mobs clave.
6. **`D2` Player Nametag Callout** — edición rápida sobre gameplay real.

---

## 5. Nota sobre `mcicons/minecraft-assets` (referencia de estructura)

La bóveda observada agrupa **30,208 archivos** en `Minecraft` (12,958), `Dungeons`, `Dungeons II`, `Legends` y `Story Mode`, con 11 carpetas base (`Mobs`, `Sounds`, `Items`, `Blocks`, `Interface`, `Particles`, `Backgrounds`, `Tools`, `Armor`, `Weapons`, `Titles`) en `PNG`/`WEBP`/`OGG`. Para nuestra librería local, conviene mantener **solo los assets necesarios** (extraídos de Minecraft Java local / `MCPrep` o descargados manualmente cuando corresponda según términos) en vez de acumular miles de archivos sin uso.

---

## 6. Pendiente para cerrar tokens visuales

Este catálogo fija **estructura y ritmo** inspirados en ccLeaf y referencias de `@SpeedSilver`/`@Sword4000` ([speedsilver-sword4000-style.md](speedsilver-sword4000-style.md)).

## 7. Estándar de acabado v3 — Lecciones de auditoría (2026-12-19)

En la primera pasada las 17 plantillas quedaron **demasiado planas** (figuras sólidas sin luz ni profundidad, sombras duplicadas rígidas, cero efectos GPU de EffectCraft). Para que cualquier agente alcance el nivel de **`ccLeaf`** sin repetir esos errores:

- **Benchmarks aprobados v3 (inspeccionar antes de crear o pulir):**
  - `assets/hud-templates/a1-item-showcase/preview_on_scene.png`
  - `assets/hud-templates/b1-crafting-recipe/preview_on_scene.png`
  - `assets/hud-templates/c1-mob-vs-mob-clash/preview_on_scene.png`
- **Receta mínima de polish GPU en EffectCraft:**
  1. **Fondo/panel:** `ec.generate.gradientramp` radial (nunca rectángulos de color sólido plano) + `ec.noise.fractal` sutil en modo `Screen` cuando aplique atmósfera.
  2. **Luz del héroe:** halo radial con `layer.setBlendMode` `Screen` + `ec.blur.gaussian`, y partículas `ec.sim.ccparticlesystems2` en `Add` (coordenadas en **píxeles de la capa**, nunca `0..1`).
  3. **Tipografía y sprites:** `ec.perspective.bevelalpha` en titulares grandes, doble `ec.perspective.dropshadow` (sombra corta dura + sombra ambiental blanda), `ec.generate.cclightsweep` animado, `ec.blur.directional` en entradas rápidas de texto y paneles (no en sprites con [cadencia variable](cadencia-variable.md)) y `ec.stylize.glow` contenido en sprites (`threshold: 70–74`, `intensity: 0.22–0.28`).
  4. **Prohibido:** poner `ec.stylize.ccvignette` sobre un sólido negro cubriendo la comp (apaga blancos y colores), usar bordes violetas (`A3`), o reutilizar el rig facial `Player FancyFeet` (`player_3d.png`).
- **Personajes 3D:** seguir siempre [mc-blender-cinematic](../.agents/skills/mc-blender-cinematic/SKILL.md) — **rigs planos (`Simple Rig`, cara solo 2D en textura)**, texturas **Bare Bones**, sombras suaves, `Dynamic Sky` azul tráiler y `Glare` modo `Bloom` controlado.
- **Revisión obligatoria:** abrir `preview_on_scene.png` (compuesto sobre escena oscura) y verificar cero cajas negras, cero texto montado/ilegible, cero bordes fuera de marca y contraste alto.
