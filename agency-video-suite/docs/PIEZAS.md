# Piezas reutilizables de Agency Video Suite

Búscalas aquí **antes** de escribir una escena, transición, cursor o tarjeta. Equivalente a `minecraft-video-suite/docs/PIEZAS.md`.

**Una pieza es el punto de partida, no la plantilla rígida.** Ajusta tokens de marca en `.k { ... }` de `kit.css`, tiempos, ángulos y encuadres al brief del cliente. Cuando una pieza nueva se apruebe en un episodio, súmala a este catálogo.

---

## 1. Librería de movimiento y profundidad: `motion-kit.css` + `motion-kit.js` (`window.AM`)

Ubicación canónica: `assets/hud-templates/agency-kit/assets/` (copiada automáticamente por `tools/new-episode.ps1` y `-SyncKit`). Benchmark visual vivo (`20 s`, 5 capítulos rotulados con sus funciones): `assets/hud-templates/agency-kit/showcase-motion/`.

### Clases CSS (`motion-kit.css`)

| Clase | Qué entrega | Nivel / Patrón |
| :--- | :--- | :--- |
| `.am-stage` / `.am-stage--light` | Lienzo con luz direccional radial sutil (mata el fondo plástico plano) | Base v3 |
| `.am-grain` | Textura de grano fino SVG monocromo (calidez editorial sin pesar) | Base v3 (`@ahmed_fx3000`) |
| `.am-persp` + `.am-device` / `.am-device--phone` | Escenario `perspective: 1800px` con bisel, borde especular `1px` y sombra de contacto de 2 paradas (cero glow offset 0) | `U1` (`@eth.motion`) |
| `.am-card` / `.am-card--light` | Superficie elevada con highlight superior de `1px` y sombra real desplazada | Base v3 |
| `.am-cursor` | Puntero vector nítido con sombra de contacto real (sustituye discos planos) | `U2` (`@dnyxstudioss`) |
| `.am-ripple` | Onda concéntrica de clic contenida | `U2` |
| `.am-mask` | Ventana `overflow: hidden` para revelaciones arquitectónicas de texto/imagen | `C2` (`@tempolabb`) |
| `.am-seg` + `.am-seg__thumb` + `.am-seg__opt` | Selector segmentado con thumb deslizante | `U4` (`@ahmed_fx3000`) |
| `.am-wave` + `.am-wave__bar` | Barras verticales de onda sonora minimalista | `U5` (`@bezier_lab`) |
| `.am-ticks` / `.am-ticks--light` | Regla de *ticks* estilo rollback/timeline (variante oscura y clara) | `U6` (`@bezier_lab` Vercel) |
| `.am-scrub` + `.am-scrub__bar` + `.am-scrub__fill` | Meta-scrubber horizontal por capítulos al pie | `C3` (`@itswylvo`) |

| `.am-sheen` | Reflejo diagonal contenido; `AM.lightSweep` lo crea solo dentro de `.am-device` / `.am-card` | `U7` |
| `.am-defocus` | Estado inicial desenfocado de una capa que luego enfoca `AM.rackFocus` | `M8` (`@eth.motion`) |
| `.am-type` / `.am-caret` | Texto mecanografiado y cursor de texto | `C6` |
| `.am-pillswap` | Pill de titular con palabras en rodillo | `C5` (`@eth.motion` Clyro) |
| `.am-odo` | Rodillo vertical de dígitos | `C4` (`@dnyxstudioss`) |
| `.am-wires` | SVG a pantalla completa para los conectores | `C7` (`@tempolabb`) |
| `.am-toast` | Notificación flotante | `U8` (`@itswylvo` Tapstitch) |
| `.am-loupe` | Lupa con mango; tamaño en `--am-loupe` (`340px`) | `U9` (`@itswylvo` TwelveLabs) |

### Funciones JS (`window.AM` v4 en `motion-kit.js`)

`at` es siempre el segundo absoluto en la línea de tiempo. Donde dice `sel` vale un selector o un nodo.

**Base**

| Función | Firma | Qué hace |
| :--- | :--- | :--- |
| `AM.ease` | `{ expo, whip, travel, settle, spring }` | Curvas medidas de `@tempolabb` / `candela-promo`, más el spring por defecto |
| `AM.spring` | `({ stiffness = 170, damping = 22, mass = 1 })` → `ease` con `.duration` | Spring amortiguado sin estado. Usa `duration: fn.duration` para que asiente a su velocidad real. El de por defecto rebota un `0.6 %`; un `damping` por encima del crítico se trata como crítico |
| `AM.ready` | `()` → promesa | Carga las fuentes. **Obligatorio** antes de montar la línea de tiempo si se usa una función que mide el DOM (ver «Reglas de uso») |
| `AM.ensureFilters` | `()` → `<svg>` | Crea una sola vez el SVG de filtros. Lo llama `directionalBlur` |
| `AM.directionalBlur` | `(tl, sel, at, { axis: "x"\|"y", from = 28, to = 0, duration = 0.3, ease })` → fin | Desenfoque en un solo eje (`stdDeviation="X 0"` / `"0 Y"`). Al llegar a `0` quita el filtro |

**Cámara, luz y continuidad**

| Función | Firma | Qué hace |
| :--- | :--- | :--- |
| `AM.cameraMove` | `(tl, sel, from, to, at, { duration = 1.8, ease, sheen })` | Empuje/tilt 3D (`M6` / `U1`). Con `sheen: true` el reflejo cruza con la misma curva y sentido que el giro |
| `AM.lightSweep` | `(tl, hostSel, at, { duration = 1.1, ease, opacity = 1, reverse })` → fin | Reflejo diagonal dentro del contenedor (`U7`) |
| `AM.cameraWhip` | `(tl, outSel, inSel, at, { dir, dist = 200, blur = 28, duration = 0.42 })` → costura | Whip con desenfoque direccional real (`M2`). Aplícalo al contenido, no al fondo |
| `AM.matchCut` | `(tl, outSel, inSel, at, { scaleFrom, scaleTo, blur, duration })` → costura | Match-cut escalado (`M3`) |
| `AM.polarityFlip` | `(tl, hideSel, showSel, at, { onFlip })` | Inversión seca oscuro↔claro (`M4`). `onFlip` no se deshace al rebobinar: para colores usa `tl.set` |
| `AM.parallaxLayer` | `(tl, sel, depth, at, { x = -160, y = 0, duration = 2, ease })` | Mueve una capa `x·depth`, `y·depth`. `0` = fondo infinito, `1` = frente. Una llamada por capa (`M7`) |
| `AM.rackFocus` | `(tl, focusSel, blurSel, at, { blur = 10, duration = 0.55, ease })` → fin | Pasa el foco de un plano a otro (`M8`). La capa que empieza borrosa lleva `.am-defocus` |
| `AM.sharedMorph` | `(tl, fromSel, toSel, at, { duration = 0.62, ease })` → fin | Un contenedor se convierte en otro: posición, tamaño, radio, color y escala del contenido (`M9`) |
| `AM.arcTravel` | `(tl, sel, p0, ctrl, p1, at, { duration = 0.62, fromD = 40, toD, ease, show })` → fin | Objeto héroe en curva Bézier (`M1`). Se pueden encadenar tramos sobre el mismo elemento |
| `AM.steppedBox` | `(tl, sel, at, { from, to, duration })` | Apertura `clip-path` (`M5`) |
| `AM.breathe` | `(tl, sel, at, duration, { amp, y })` | Respiración sutil en holds (`M6`) |

**Interacción**

| Función | Firma | Qué hace |
| :--- | :--- | :--- |
| `AM.cursorArc` | `(tl, cursor, from, to, at, { duration = 0.52, aim = [0.5, 0.5], ripple, rippleX, rippleY, rippleScale, target, arcLift = -70, exit })` → `press` | `to` acepta `[x, y]` o un selector: mide el destino **en el instante del clic**, apoya la punta en `aim`, coloca la onda y presiona ese elemento (`target: false` lo evita). `from: null` sigue desde el clic anterior (`U2`) |
| `AM.segSwitch` | `(tl, thumbSel, xTo, at, { activeOpt, prevOpt, activeColor, dimColor, outSel, inSel, duration, ease })` → fin | Con `xTo: null`, `activeOpt` (índice desde `0` o selector) da posición y ancho reales (`U4`) |
| `AM.morphPill` | `(tl, btn, { bg, color, width, radius, labelOut, labelIn, displayIn }, at, { duration = 0.3, ease })` → fin | Las etiquetas nunca coinciden, dure lo que dure. `width: "auto"` mide la etiqueta nueva; si la pill encoge, espera a que salga la vieja (`U3`) |
| `AM.toast` | `(tl, sel, at, { from: "top"\|"bottom", dist = 110, hold = 1.4, ease, duration, blur = 10 })` → fin | Entrada con spring y salida corta. `hold: false` lo deja en pantalla (`U8`) |
| `AM.focusLoupe` | `(tl, loupeSel, sourceSel, stops, at, { zoom = 2.2, duration = 0.7, hold = 0.7, exit, ease })` → fin | Lupa con una copia ampliada de la fuente. `stops`: selectores o `[x, y]` dentro de la fuente (`U9`) |

**Texto, datos y diagramas**

| Función | Firma | Qué hace |
| :--- | :--- | :--- |
| `AM.typeCaret` | `(tl, sel, text, at, { cps = 18, lead = 0, hold = 0.8, seed, keep, handoff, morph })` → fin | Mecanografía con ritmo irregular fijo y cursor que parpadea. `handoff: "#pill"` convierte el cursor en ese elemento (`C6`) |
| `AM.pillSwap` | `(tl, pillSel, words, at, { every = 0.9, duration = 0.42, blur = 9, ease })` → fin | Rodillo de palabras; la pill ajusta su ancho con spring. `at` es el primer cambio (`C5`) |
| `AM.odometer` | `(tl, sel, value, at, { from = 0, duration = 1.2, stagger = 0.06, blur = 5, format, ease })` → fin | Rodillo real de dígitos para enteros. La cifra va en `facts.md` o rotulada como ejemplo (`C4`) |
| `AM.trimConnect` | `(tl, svgSel, fromSel, toSel, at, { dir: "x"\|"y", duration = 0.7, stagger = 0.09, ease })` → fin | Dibuja curvas desde cada origen hasta un destino. `dir: "y"` para vertical (`C7`) |
| `AM.blurWords` | `(tl, sel, at, { stagger, blur, y, duration })` | De blur a foco, palabra a palabra (`C1`) |
| `AM.maskSlide` | `(tl, sel, at, { fromY, duration, stagger })` | Revelación dentro de `.am-mask` (`C2`) |
| `AM.waveform` | `(tl, barsSel, at, duration, { seed, min, max, speed })` | Barras de audio deterministas (`U5`) |
| `AM.scrubber` | `(tl, fillsSel, durations, { labelEl, labels })` | Progreso por capítulos (`C3`) |

**Reel de fotos recortadas** (flujo en [WORKFLOW.md](WORKFLOW.md))

| Pieza | Firma | Qué hace |
| :--- | :--- | :--- |
| `.am-layer[data-z]` | capa a pantalla completa | `data-z` negativo = lejos, positivo = cerca. La mueve la cámara; anima el hijo, no la capa |
| `.am-cutout` (`--mono`) | `<div class="am-cutout" style="left; top; width"><img src="assets/img/x.png"></div>` | Foto recortada con sombra desplazada. Si pisa una palabra a propósito, añade `data-layout-allow-occlusion` o el check bloquea el render (`text_occluded`) |
| `.am-huge` / `.am-line` | palabras en `<span>` | Palabra gigante detrás del objeto y línea de apoyo |
| `AM.sceneCamera` | `(tl, capas, at, duracion, { from = 1.12, settle = 1.3, creep = 1.04, y, driftY })` → fin | Llega, asienta y sigue avanzando, con paralaje por `data-z` |
| `AM.landOn` | `(tl, sel, at, { fall = 0.38, height = 1920, bounce = 16 })` → `at` | El objeto cae y **aterriza** en `at` |
| `AM.sayWords` | `(tl, spans, tiempos, { offset, duration = 0.5, pop, blur })` → fin | Cada palabra entra en su segundo; acepta números o palabras de `words.json` |
| `AM.cutoutLight` | `(tl, sel, at, { duration = 2.4 })` → fin | Luz que cruza solo la silueta del recorte |

### Reglas de uso v4

- **Fuentes primero.** `cursorArc` con selector, `segSwitch` con `xTo: null`, `morphPill` con `width: "auto"`, `sharedMorph`, `pillSwap`, `typeCaret` con `handoff`, `trimConnect` y `focusLoupe` miden el DOM al montar. Monta la línea de tiempo dentro de `AM.ready().then(() => { ... })` y registra `window.__timelines[...]` al final de ese bloque.
- **Orden.** Llama a las que miden después de añadir los tweens que mueven o cambian ese destino (cámara, `pillSwap`, etc.).
- **`sharedMorph`:** el destino es un contenedor con `overflow: hidden`, `visibility: hidden` y **un solo hijo** con todo su contenido. Origen y destino no deben estar girados en 3D, y para verse la etiqueta de origen no puede quedar en un contexto de apilado inferior.
- **`focusLoupe`:** la lupa va después de la fuente en el DOM. Llámala antes de animar piezas internas de la fuente por selector, para que la copia se anime igual.
- **Prueba:** `assets/hud-templates/agency-kit/tests/motion-kit.html` compara el estado al avanzar, rebobinar y saltar. Ábrela en el navegador tras tocar el kit: el título debe decir `OK`.

---

## 2. Primitivas heredadas de `kit.js` / `kit.css` (auditorías y redlines)

| Pieza | Dónde | Para qué |
| :--- | :--- | :--- |
| `window.K` (`countUp`, `typeOn`, `highlight`, `strike`, `progress`, `drawPath`, `clock`) | `assets/hud-templates/agency-kit/assets/kit.js` | Contadores tabulares, mecanografía, subrayado animado, tachado, barras de progreso, `strokeDashoffset` y reloj mono |
| `.k-browser`, `.k-redbox`, `.k-marker`, `.k-note`, `.k-popup`, `.k-crop`, `.k-ruler-top`, `.k-ruler-left` | `assets/hud-templates/agency-kit/assets/kit.css` | Maquetas de auditoría antes/después (modelo: `episodes/test-01/`) |

---

## 3. Piezas aprobadas de episodios anteriores

| Pieza | Origen | Qué resuelve | Reutilización |
| :--- | :--- | :--- | :--- |
| **Mapa vectorial real + Heatmap KDE** | `episodes/candela-promo/edit/mapa.py` + `motion/assets/mapa.js` | Renderiza calles reales OSM/OpenMapTiles, edificios, agua, calor Gaussiano por rampa de tokens `--k-heat` y rótulos con evasión de colisiones | Cualquier cliente con mapa real (locales, hoteles, clínicas, entregas) |
| **Motor de cámara logarítmica + `brasa(t)`** | `episodes/candela-promo/motion/assets/candela.js` | Zoom logarítmico `mezcla(a, b, k)` + proyección `proy(p, t)` + arco cuadrático continuo (`arco`) | Base de `AM.arcTravel` y cámaras de mapa continuo |
| **Mecanismo de marca «la mecha»** | `episodes/candela-promo/motion/compositions/marca.html` | C abierta con `strokeDashoffset` + punto héroe que aterriza exacto en la punta superior | Específico de **Candela** |
| **Auditoría `3 errores`** | `episodes/test-01/motion/compositions/audit.html` | Demo antes/después de landing ficticia rotulada, cierre de popup y reducción de 5 botones a 1 CTA | Auditorías rápidas de landings para agencia web |

---

## 4. Parejas de SFX aprobadas (`_shared/assets/sfx/`, CC0 / generated)

| Acción visible | SFX recomendado | Notas |
| :--- | :--- | :--- |
| Apertura / flip grande | `impacts/hits/soft-cinematic-impact_10342426.mp3` | Recortar `dur: 1.5–1.9`, `fade: 0.5–0.8` |
| Cierre / aterrizaje héroe | `impacts/impact_deep.wav` | Solo 1–2 veces por video |
| Whip / deslizamiento | `whooshes/whoosh/slide-whoosh_06f1cccc.mp3` | Alinear por onset en el pico de blur |
| Transición aire / card | `whooshes/swipe-whoosh_b7ae7822.mp3` | No repetir más de 2 veces seguidas |
| Entrada escena oscura | `whooshes/deep-whoosh-1_eab8a6e2.mp3` | Recortar `dur: 1.4–1.8` |
| Clic cursor / botón (`press`) | `ui/click_001.wav` / `ui/click_002.wav` | Usar el valor `press` devuelto por `AM.cursorArc` |
| Pop pineo / confirmación | `ui/pop/pop-01-wav_b71550f1.mp3` / `ui/pop/pop-02-wav_d2d7debd.mp3` | Alternar `pop-a` / `pop-b` para no sonar mecánico |
| Ticks / regla / scrubber | `ui/tick_001.wav` | Volumen `0.35–0.55` |
| Subida previa al remate | `risers/riser_short.wav` | Arrancar `1.0–1.3 s` antes del beat de marca |

*(Buscar alternativas siempre con `node ..\_shared\tools\sfx-find.mjs <palabra> --free`.)*

---

## 5. Plantillas y librerías de componentes (HyperFrames Catalog · EffectCraft · MIT)

Antes de codificar un marco de dispositivo, gráfica, transición o animación compleja desde cero, revisa estas tres fuentes locales/open-source (**cero Higgsfield** y **cero dependencias SaaS de pago**). Todo lo importado se adapta a los tokens `.k { ... }` de `kit.css` y pasa el filtro de [`../../_shared/IMPECCABLE-VIDEO-FLOOR.md`](../../_shared/IMPECCABLE-VIDEO-FLOOR.md).

### A. Catálogo oficial de HyperFrames (`452` moves locales) + `13` presets de frame

Buscar en local (siempre con query **en inglés**; no envía nada fuera) e instalar dentro de `episodes/<ep>/motion/`:

```powershell
node ..\_shared\skills\hyperframes\scripts\plugin-cli.mjs catalog --query "before after device" --json
node ..\_shared\skills\hyperframes\scripts\plugin-cli.mjs add <nombre> --json
```

**Selección verificada para Agency / SaaS:**

| Categoría | Moves verificados en `catalog` | Cuándo usarlos |
| :--- | :--- | :--- |
| **Dispositivos y Producto** | `browser-device-stage`, `parallax-device-dive`, `multi-device-splay`, `vfx-iphone-device` *(GLTF iPhone 15 Pro Max + MacBook Pro con HTML-in-Canvas)* | Demos de apps/webs cuando `.am-device` en CSS se queda corto o hace falta 3D real sin salir de HyperFrames |
| **Auditorías antes/después** | `before-after-wipe`, `mk-specs-list`, `grid-card-assemble`, `marker-checklist-card` | Comparativas visuales, checklists de auditoría y feature tours |
| **Interacción SaaS / AI UI** | `cursor-drag-drop`, `pull-to-refresh`, `agent-cursor`, `ai-chat-reveal`, `ai-answer-rank`, `macos-notification`, `code-diff` | Flujos interactivos de apps, Kanban, chat/IA y notificaciones |
| **Datos y Gráficas** | `animated-bar-chart`, `data-chart`, `bar-chart-race` | Métricas verificadas de `facts.md` cuando un solo odómetro no basta |
| **Transiciones y Captions** | `zoom-through-transition`, `directional-wipe`, `transitions-scale`, `caption-clip-wipe`, `caption-editorial-emphasis` | Empalmes fluidos entre escenas y subtítulos cinéticos sobre UI |

Además, existen **`13` presets visuales locales** en `..\_shared\skills\hyperframes\assets\frame-presets\` (los más útiles para Agency/SaaS: `code-editorial`, `bold-poster`, `cobalt-grid`, `editorial-forest`, `cartesian`, `blockframe`, `broadside`, `blue-professional`).

### B. Plantillas de EffectCraft (`assets/hud-templates/effectcraft/*.ectemplate`)

Cuando un plano necesite **motion blur óptico real, cámara 3D, iluminación/reflejos físicos o compositing avanzado** que HTML/CSS no resuelve limpio:
- Guarda la composición parametrizada como `.ectemplate` en `assets/hud-templates/effectcraft/` y renderízala con `effectcraft-cli render --template T.ectemplate --values V.json --out <archivo>` (MP4 o PNG/ProRes con alfa para combinar en FilmCraft o HyperFrames).
- Plantillas prioritarias a construir al producir el primer episodio en EffectCraft: `device-hero-tilt.ectemplate` (dispositivo 3D con reflejo real), `screen-zoom-callout.ectemplate` (zoom cinematográfico sobre grabación real de pantalla) y `before-after-split.ectemplate`.

### C. Librerías open-source compatibles offline con HyperFrames (MIT / Apache 2.0)

Para mantener el contrato determinista de HyperFrames (sin `fetch` en render, sin `Math.random()` sin semilla, todo gobernado por `gsap.timeline`): **descarga o bundlea los archivos localmente** en `motion/assets/vendor/` (o `assets/icons/`), nunca dependas de CDNs frágiles al exportar:

| Librería | Licencia | Qué aporta a Agency / SaaS | Uso recomendado |
| :--- | :--- | :--- | :--- |
| **[Lunetta](https://github.com/AkshitTiwarii/lunetta)** | MIT | **227 marcos SVG limpios de dispositivos** (teléfonos, laptops, navegadores, tablets, watches) sin dependencias ni logos; envuelve imagen, video o HTML vivo | `<lunetta-frame>` o SVG directo cuando el cliente pida un hardware concreto |
| **Lucide / Phosphor / Tabler Icons** | ISC / MIT | Íconos SVG de trazo uniforme (sustituye emojis y SVGs improvisados) | Guardar solo los SVG usados en `assets/icons/` con un mismo `stroke-width` |
| **Rough.js** | MIT | Trazos editoriales dibujados a mano deterministas (`seed` fijo): círculos, subrayados, flechas | Anotaciones orgánicas sobre capturas reales en auditorías de webs |
| **Apache ECharts / D3** | Apache 2.0 / ISC | Gráficas vectoriales/canvas reales de alta precisión (líneas, áreas, barras, comparativas) | Dashboards y casos de estudio con datos reales de `facts.md`, animando progreso desde `tl` de GSAP |

### D. Archivos de material real CC0 / Dominio Público (con `sources.csv` obligatorio)

Cuando el video necesite metraje, fotografía o grabado real (y no se deba sustituir por formas dibujadas ni IA generativa de pago):
- **Fuentes permitidas (verificar licencia por ítem en `episodes/<ep>/sources.csv` con `title, author, link, licence`):** **Wikimedia Commons**, **Internet Archive**, **NASA Image & Video Library**, **The Met Open Access (CC0)**, **Rijksmuseum**, **Library of Congress** y **Biodiversity Heritage Library**.
- **Regla de integración:** si el ítem es una imagen fija, darle vida (capas de profundidad/paralaje, cámara o textura) y pasar todas las fuentes heterogéneas por **un mismo *grade* unificado** (negros consistentes, saturación, grano sutil y blur en movimientos rápidos) para que parezcan una sola película.
