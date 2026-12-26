# Catálogo de Patrones de Animación — Agency & SaaS Motion Graphics

> **Origen:** síntesis ejecutable de los **`34` Reels de Instagram** descargados (`68` *spritesheets* + `analysis.csv` medidos en `references/`) y el estudio visual de **`@tempolabb`** (YouTube, `19` miniaturas + `6` videos), más el framework narrativo en español de **`@mateo.dibenedetto`** (`DhRIAJcBieB`).
> **Equivalente en Minecraft:** `minecraft-video-suite/references/mc-animation-patterns.md`.
> **Regla:** aquí viven **estructura, física, curvas, composición y recetas `window.AM` (`motion-kit.js`)**. No copia assets, marcas ni exports de terceros. Respeta siempre [`../../_shared/IMPECCABLE-VIDEO-FLOOR.md`](../../_shared/IMPECCABLE-VIDEO-FLOOR.md).

---

## 1. Hallazgos medidos en las referencias reales (`analysis.csv`, 2026-12-22)

| Creador | Top pieza medida | FPS | Duración | Cortes (`scene > 0.18`) | Loudness | Qué explica su acabado |
| :--- | :--- | :-: | :-: | :-: | :-: | :--- |
| **`@bezier_lab`** | `ElevenLabs` (`177 K`, **`261×`** subs) | **`60`** | `20.01 s` | **`0`** | `-14.2 LUFS` | Inversión seca claro↔oscuro, punto/cursor héroe continuo, `waveform` viva, cero cortes duros. |
| **`@bezier_lab`** | `Vercel` (`2.1 K`) | **`60`** | `14.07 s` | `2` | `-14.1 LUFS` | Máscara tipográfica, regla de *ticks*, rollback + `✓ Restored`. |
| **`@eth.motion`** | `Clyro` (`54 K`, **`178×`** subs) | **`60`** | `17.37 s` | **`0`** | `-14.1 LUFS` | UI clara de precisión Apple-grade, *pill swap*, recorte físico en frase, progreso real. |
| **`@eth.motion`** | `ethkit` (`4.00%` likes, `1.15%` shares) | **`60`** | `16.60 s` | **`0`** | `-14.2 LUFS` | Panel inclinado 3D (`perspective`), botón ampliado + cursor, pivote claro→oscuro→claro. |
| **`@itswylvo`** | `Shazam breakdown` (`98.6 K`, **`34.4×`** vs. ad suelto) | **`60`** | `14.31 s` | **`0`** | `-14.1 LUFS` | Meta-scrubber inferior por capítulos + guías limpias + `0` cortes duros. |
| **`@itswylvo`** | `Tapstitch` (`58.1 K`, `1.27%` shares) | **`60`** | `28.01 s` | `7` | `-14.1 LUFS` | UI real + **textura física/macro real** + toast + cierre corto (`tempo 17–23%`). |
| **`@illdari`** | `Strava AI` (`60 fps`, `tempo 17.1%`) · `Spotify globe` (`446 K`) | **`60`** | `20.21 s` | **`2`** | `-14.6 LUFS` | Mapa oscuro 3D inclinado + ruta viva + iPhone 3D girando 180° + *tint blur* de marca. |
| **`@kewin.wav`** | `can't get enuff` / `birdbrain` (`tempo 34–37%`) · `grid` (`44 K` likes) | `25–30` | `11.1 s` | `19–30` | `-14.1 LUFS` | Grillas elásticas sincronizadas (`CSS Grid`), curva `(0.00, 0.74, 0.00, 0.99)`, collage foto+vector. |
| **`@keremgok.ai`** | `DhRL-YhIGaS` *(Opus 5.6, `tempo 27.9%` / `84 BPM`)* | `24` | `26.33 s` | **`60`** | `-14.0 LUFS` | Rima visual por silueta/centro, archivo CC0 real, *grade* unificado, texto *knockout* con video y trazo rojo cruzando cortes. |
| **`@dnyxstudioss`** | `Sidechime` (`21.3 K` en 2 días, `6.42%` likes) | `24` | `18.09 s` | `5` | `-14.0 LUFS` | Flujo `prompt → clic ↑ → respuesta → odómetro → marca`, loop cerrado. |
| **`@ahmed_fx3000`** | `Cosmos` (`210 K`, **`6.57%` likes / `1.22%` shares**) | `29.97` | `26.19 s` | `74` | `-14.1 LUFS` | Fotografía editorial real, *match-cut* `Mo\| → Moodboard\|`, split vivo `control → resultado`. |
| **`@tryholo.ai`** | `Deq1nUPMqtr` (`272 K`, `40–92%` comment/like) | `25–30` | `9.8–60.2 s` | `1–50` | `-14.1 LUFS` | Dolor saturado → negro puro → UI limpia + CTA por entregable concreto en comentarios. |
| **`@mateo.dibenedetto`** | `DhRIAJcBieB` (`~257 pal/min`, `0` silencios) | `24` | `96.25 s` | `30` | `-14.1 LUFS` | Espina narrativa de 5 pasos: conflicto → escena real → fricción → revelación → resolución. |
| **`@tempolabb`** *(YT)* | `OAMVCyAEj78` (`7.7 K`, `4.38%` likes) | — | `19:47` | — | — | Curva **`cubic-bezier(0.00, 0.80, 0.18, 1.00)`** (`expo`), *stepped box*, *word-by-word blur*, *trim paths*. |

**La ley que salió de los datos:** casi todas las piezas puras de UI motion que rompen alcance (`@bezier_lab`, `@eth.motion`, `@itswylvo`) corren a **`60 fps` con `0` cortes duros** y **`-14.0` a `-14.2 LUFS`**. No son diapositivas cortadas a `30 fps`: **una escena se transforma en la siguiente**.

---

## 2. Sistema Base v3 — Agency Native Motion

Tokens por defecto de `agency-kit` (se sobre-escriben **por cliente** en el bloque `.k { ... }` de `motion/assets/kit.css`; las escenas usan siempre `var(--k-*)`):

| Rol | Default Agencia (`test-01`) | Ejemplo marca propia (`candela-promo`) | Uso |
| :--- | :--- | :--- | :--- |
| **Display** | `Bricolage Grotesque` (OFL local) | `Bricolage Grotesque` | Titulares con `font-stretch` óptico (`78%–92%`) y tracking `-0.02em` a `-0.03em`. |
| **Datos / UI** | `JetBrains Mono` (OFL local) | `JetBrains Mono` | **Solo** cifras `tabular-nums`, horas, coordenadas, métricas, ticks y scrubber. |
| **Fondo oscuro** | `#18191B` (elev `#222427`) | `#121110` (elev `#1C1B19`) | Lienzo nocturno/SaaS con iluminación radial sutil (`.am-stage`), **nunca plano muerto**. |
| **Fondo claro / papel** | `#F4F3F0` (card `#FFFFFF`) | `#F4F3F0` (card `#FFFFFF`) | Lienzo editorial tipo `@eth.motion`/`@dnyxstudioss` con micro-retícula o grano sutil. |
| **Acento único** | `#E0401F` (señal) | `#E3884A` (brasa) | Solo acción, foco, estado activo y objeto héroe. **Máx. 3 colores fijos** por video. |
| **Confirmación** | `#2D7D5B` / `#7FAE90` | `#7FAE90` | Opcional, solo para estado `✓` confirmado. |

**Curvas medidas (`window.AM.ease` en `motion-kit.js`):**
- `AM.ease.expo` = `cubic-bezier(0.00, 0.80, 0.18, 1.00)` — entradas rápidas y sedosas de UI/texto (`@tempolabb`; variante más elástica de `@kewin.wav` medida en Graph Editor: `cubic-bezier(0.00, 0.74, 0.00, 0.99)`).
- `AM.ease.whip` = `cubic-bezier(0.79, 0.00, 0.19, 0.99)` — barridos/wipes geométricos y cámara entre beats (`@tempolabb`).
- `AM.ease.travel` = `cubic-bezier(0.60, 0.00, 0.20, 1.00)` — trayectorias continuas del objeto héroe (`candela-promo` / `@bezier_lab`).
- `AM.ease.settle` = `cubic-bezier(0.16, 1.00, 0.30, 1.00)` — micro-asentamientos y salidas más rápidas que entradas (`IMPECCABLE`).
- `AM.ease.spring` = `AM.spring({ stiffness: 170, damping: 22 })` — asentamiento orgánico en `0.63 s` con `0.6 %` de rebote. Para posición y tamaño, nunca para opacidad ni color.

---

## 3. Catálogo de Patrones Ejecutables (`window.AM` v4 — `motion-kit.js`)

Firmas completas y reglas de uso: [`docs/PIEZAS.md`](../docs/PIEZAS.md) §1.

### Familia M — Cámara, Continuidad y Transiciones (`0` cortes duros)

| ID | Patrón | Duración | Referente | Receta `motion-kit.js` / `.css` | SFX (`_shared/assets/sfx/`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `M1` | **Hero Object Arc (`dot/cursor → pin → marca`)** | `0.45–1.1 s` | `@bezier_lab`, `candela-promo` | `AM.arcTravel(tl, dot, p0, ctrl, p1, at, { duration, fromD, toD, ease: AM.ease.travel })`; se encadena sobre el mismo punto | `whooshes/swipe-whoosh_b7ae7822.mp3` |
| `M2` | **Camera Whip con Blur Direccional** | `0.38–0.55 s` | `@bezier_lab`, `@itswylvo` | `AM.cameraWhip(tl, outSel, inSel, at, { dir: "x", dist: 520, blur: 40, duration: 0.6 })` sobre el contenido; el fondo cambia con `AM.polarityFlip` en la costura | `whooshes/whoosh/slide-whoosh_06f1cccc.mp3` |
| `M3` | **Match-Cut Tipográfico (`Mo\| → Moodboard\|`)** | `0.45–0.7 s` | `@ahmed_fx3000` | `AM.matchCut(tl, outSel, inSel, at, { scaleFrom: 1.18, blur: 10 })` | `ui/click_002.wav` + `whoosh` corto |
| `M4` | **Inversión Seca Oscuro ↔ Claro** | `0.00 s` (corte) | `@bezier_lab` (`177 K`) | `AM.polarityFlip(tl, darkSel, lightSel, at, { onFlip })` | `impacts/hits/soft-cinematic-impact_10342426.mp3` o `tick` |
| `M5` | **Stepped Box + Corner Brackets** | `0.35–0.5 s` | `@tempolabb` (`OAMVCyAEj78`) | `AM.steppedBox(tl, sel, at, { from, to, duration })` + `.k-crop` | `ui/tick_001.wav` + `ui/pop/pop-01-wav_b71550f1.mp3` |
| `M6` | **Camera Drift / Micro-Respiración** | Todo el hold | `IMPECCABLE`, `@eth.motion` | `AM.cameraMove(tl, sel, from, to, at, { duration })` o `AM.breathe(tl, sel, at, duration)` | *(silencio — evita `freezedetect`)* |
| `M7` | **Parallax por capas** | Todo el plano | `@eth.motion`, `@ahmed_fx3000` | `AM.parallaxLayer(tl, sel, depth, at, { x: -260, duration })`, una llamada por capa con `depth` `0–1` | *(silencio)* |
| `M8` | **Cambio de foco entre planos** | `0.5–0.75 s` | `@eth.motion`, `@ahmed_fx3000` | `.am-defocus` + `AM.rackFocus(tl, focusSel, blurSel, at, { blur: 16, duration })` | *(silencio)* |
| `M9` | **Un objeto se convierte en el siguiente plano** | `0.5–0.8 s` | `@bezier_lab`, `@eth.motion` (`ethkit`) | `AM.sharedMorph(tl, fromSel, toSel, at, { duration, ease })` (cursor → pill, pill → escena, card → panel) | `whooshes/deep-whoosh-1_eab8a6e2.mp3` |
| `M10` | **Knockout Video Type (letras = ventana de video)** | `0.18–0.35 s` / palabra | `@keremgok.ai` (`DhRL-YhIGaS`) | Palabra enorme condensada a ancho completo con `background-clip: text` / SVG `<mask>` (HyperFrames) o Track Matte (EffectCraft) sobre metraje/UI vivo cambiando al pulso | `ui/tick_001.wav` o golpe de *beat* |
| `M11` | **Trazo manual persistente cruzando cortes** | `0.6–1.4 s` | `@keremgok.ai` (`DhRL-YhIGaS`), `@kewin.wav` | Círculo/flecha orgánica (Rough.js `seed` fijo o EffectCraft *Trim Paths*) en pista superior dibujándose continua mientras el fondo/captura cambia debajo | `whooshes/swipe-whoosh_b7ae7822.mp3` |
| `M12` | **Sujeto fijo al centro + fondos ciclando + *grade* unificado** | `1.5–3.0 s` | `@keremgok.ai`, `@illdari` | Producto/dispositivo anclado al centro exacto mientras 4–8 escenarios/casos cambian detrás al pulso (cada `4–8` frames) bajo una sola pasada de color/grano | `ui/tick_001.wav` + `riser` corto |

### Familia U — Interacción UI Táctil y Profundidad Real

| ID | Patrón | Duración | Referente | Receta `motion-kit.js` / `.css` | SFX (`_shared/assets/sfx/`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `U1` | **3D Perspective Device Stage (Phone/Frame)** | `1.5–4.0 s` | `@eth.motion` (`ethkit`), `@dnyxstudioss` | `.am-persp` + `.am-device` / `.am-device--phone` + `AM.cameraMove(...)` (tilt `rotateY/X`) | `whooshes/deep-whoosh-1_eab8a6e2.mp3` |
| `U2` | **Cursor Arc Rig (curva + click + onda)** | `0.48–0.75 s` | `@dnyxstudioss`, `@eth.motion` | `.am-cursor` + `AM.cursorArc(tl, cursor, from, "#mi-btn", at, { ripple, aim, duration })`; `from: null` encadena clics | `ui/click_001.wav` en el valor `press` que retorna |
| `U3` | **Morph Button / Checkout State** | `0.25–0.38 s` | `@eth.motion` (`Shop`) | `AM.morphPill(tl, btn, { bg, color, width: "auto", radius, labelOut, labelIn }, at, { duration })` | `ui/pop/pop-01-wav_b71550f1.mp3` |
| `U4` | **Segmented Control → Live Result Split** | `0.30–0.40 s` | `@ahmed_fx3000` (`Cosmos`) | `.am-seg` + `AM.segSwitch(tl, thumbSel, null, at, { activeOpt: 1, prevOpt: 0, outSel, inSel })` | `ui/click_001.wav` + `ui/tick_001.wav` |
| `U5` | **Live Audio Waveform** | `1.2–4.0 s` | `@bezier_lab` (`ElevenLabs`), `@itswylvo` | `.am-wave` + `AM.waveform(tl, barsSel, at, duration, { seed, min, max })` | *(sincronizado con voz/SFX real)* |
| `U6` | **Tick Timeline / Rollback Ruler** | `1.0–2.5 s` | `@bezier_lab` (`Vercel`) | `.am-ticks` + desplazamiento continuo `x` + estado `✓ Restored` | `ui/tick_001.wav` (máx. 2–3 golpes clave) |
| `U7` | **Reflejo ligado al giro 3D** | `1.0–1.8 s` | `@eth.motion` (`ethkit`) | `AM.cameraMove(..., { sheen: true })` o `AM.lightSweep(tl, hostSel, at, { duration })`; uno por plano | *(silencio)* |
| `U8` | **Toast de resultado** | `0.63 s` + hold | `@itswylvo` (`Tapstitch`) | `.am-toast` + `AM.toast(tl, sel, at, { from, hold })` | `ui/pop/pop-02-wav_d2d7debd.mp3` |
| `U9` | **Lupa sobre un detalle real** | `0.7–0.8 s` por parada | `@itswylvo` (`TwelveLabs`) | `.am-loupe` + `AM.focusLoupe(tl, loupeSel, sourceSel, ["#a", "#b"], at, { zoom, hold })` | `ui/tick_001.wav` por parada |

### Familia C — Tipografía Cinética y Estructura Editorial

| ID | Patrón | Duración | Referente | Receta `motion-kit.js` / `.css` | SFX (`_shared/assets/sfx/`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `C1` | **Blur-to-Sharp Word Stagger** | `0.45–0.9 s` | `@tempolabb` (`pxLhQm0jlPE`), `@bezier_lab` | `AM.blurWords(tl, ".w", at, { stagger: 0.055, blur: 10, y: 20 })` | `ui/tick_001.wav` opcional en palabra héroe |
| `C2` | **Architectural Mask Slide** | `0.35–0.5 s` | `@tempolabb` (`dj4aCy7EJGI`) | `.am-mask` + `AM.maskSlide(tl, sel, at, { fromY: "108%" })` | `whooshes/swipe-whoosh_b7ae7822.mp3` |
| `C3` | **Meta-Scrubber por Capítulos** | Todo el video | `@itswylvo` (`Shazam` **`34.4×`**) | `.am-scrub` + `AM.scrubber(tl, fills, durs, { labelEl, labels })` | *(silencio — guía visual)* |
| `C4` | **Odómetro Tabular Verificable** | `0.8–1.4 s` | `@dnyxstudioss` (`Sidechime`) | `AM.odometer(tl, el, value, at, { from, duration })` (cifra obligatoria en `facts.md`) | `ui/pop/pop-02-wav_d2d7debd.mp3` al aterrizar |
| `C5` | **Palabra que cambia dentro de una pill** | `0.42 s` por cambio | `@eth.motion` (`Clyro`) | `AM.pillSwap(tl, pillSel, ["agenda", "cobra"], at, { every: 0.85 })` | `ui/tick_001.wav` |
| `C6` | **Mecanografía con relevo** | `~0.07 s` por letra | `@dnyxstudioss`, `@ahmed_fx3000` | `AM.typeCaret(tl, sel, text, at, { cps, handoff: "#pill" })` | teclas suaves, máx. una por letra |
| `C7` | **Conectores que convergen** | `0.7–0.8 s` | `@tempolabb` (`OAMVCyAEj78`) | `.am-wires` + `AM.trimConnect(tl, svgSel, ".origen", "#destino", at, { dir })` | `whooshes/swipe-whoosh_b7ae7822.mp3` |

### Familia E — Niveles de Fidelidad Visual (qué herramienta toca según el tipo de video)

| Nivel | Cuándo usarlo | Stack real | Acabado mínimo exigido |
| :--- | :--- | :--- | :--- |
| **Nivel 1 — Editorial UI Motion (default)** | Demos B2B rápidas, auditorías, lanzamientos tipográficos (`12–25 s`) | **HyperFrames `60 fps`** + `kit.css` + **`motion-kit.css/js`** | Iluminación radial `.am-stage` + grano sutil `.am-grain` + mínimo **1 elemento con profundidad `perspective`/sombra real o media real** por acto + `0` holds muertos > `1.0 s`. |
| **Nivel 2 — Producto Real Híbrido** | Showcases de app/SaaS o webs de clientes (`15–45 s`) | **HyperFrames `60 fps`** + capturas/video real propios + fotos licenciadas + `motion-kit` | Todo el Nivel 1 + UI real en `.am-device` con `parallax`, *zooms* suaves (`ease: AM.ease.expo`) y pruebas reales verificadas en `facts.md`. |
| **Nivel 3 — Hero Spec Ad (nivel `@bezier_lab` / `@itswylvo`)** | Pieza insignia de portafolio o lanzamiento principal con objetos 3D iluminados | **Blender / EffectCraft** (renders de dispositivo/objeto 3D con luz real, PNG alfa o MP4 limpio) **+** composición en HyperFrames/FilmCraft | El objeto héroe tiene volumen, reflejos y sombra real de motor 3D; HTML/GSAP no intenta simular un AirPods ni un tornamesa 3D con `div`. |

---

## 4. Estándar de acabado v3 — Checklist obligatorio (anti-salida-plana)

Equivalente directo a la §7 de `mc-animation-patterns.md`. Ningún borrador de `agency-video-suite` pasa a sonido si falla cualquiera de estos puntos:

1. **Cero escenas "cajas planas sobre fondo liso":** cada beat usa `.am-stage` (luz direccional + grano sutil `.am-grain`) y profundidad por capas (`.am-device` con `perspective`, `.am-card` con borde interno + sombra de contacto en 2 paradas, mapa real, foto licenciada o capa 3D).
2. **FPS por defecto = `60` en UI motion puro** (solo `30`/`24` si hay metraje *live-action*/talking-head nativo a esa cadencia).
3. **Transiciones vivas, no *slides*:** priorizar continuidad (`AM.arcTravel`, `AM.cameraWhip`, `AM.matchCut`, `AM.morphPill`) sobre `fadeOut → corte → fadeIn`.
4. **Interacción con física real:** prohibidos discos planos estáticos haciendo de dedo. Usar `.am-cursor` + `AM.cursorArc` (trayectoria curva + presión `0.86` + onda) y reacción visible del control.
5. **Cero congelados reales (`freezedetect`):** todo hold > `0.8 s` lleva cámara viva (`AM.cameraMove`), progreso real (barra/reloj/arc) o respiración (`AM.breathe`).
6. **Contraste y piso tipográfico:** lectura `≥ 28 px` en `1080` corto, contraste `≥ 4.5:1` / `3:1`, `tabular-nums` en cifras, `0` eyebrows/kickers sobre titulares, `0` glows offset 0, `0` morados/violetas.
7. **Licencias y hechos verificados:** cada dato en `facts.md`; cada foto con fuente y permiso explícito (revisar `sources.txt` antes de usar carpetas de terceros).
8. **Loudness final:** `-14.0 LUFS ± 0.3`, True Peak `≤ -1.5 dBTP`, `0` silencios no intencionales `≥ 1 s` en piezas sin voz.
9. **Actividad visual real (`tempo.py`):** correr `python ..\_shared\tools\tempo.py <video.mp4> --tail 1.2`. Si la mediana cae por debajo de `~6–8 %` o `> 25 %` del cuerpo queda en `< 1 %`, el video se siente lento aunque `freezedetect` dé `0` (referencia: `@itswylvo` `17–23 %` mediana / `~1 %` quieto vs. `candela-promo-v2` `2.4 %` / `45.4 %`).

---

## 5. Dirección cinematográfica y 8 mecánicas físicas (adaptadas de `Leonxlnx/cinetic`, MIT)

Lo que separa un «slide HTML limpio» de un *launch film* al nivel de `@itswylvo` / `@illdari` / `@kewin.wav`:

### 6 reglas de dirección antes de pulir micro-animaciones
1. **Test de desnudez:** oculta el titular grande, congela la cámara y esconde el cursor; si solo queda un panel flotando, rediseña el sujeto del plano. Nunca repitas el mismo layout «texto izquierda + card derecha» en 3–4 beats seguidos.
2. **Ritmo interno por frase:** busca **2–3 evoluciones visuales** dentro de una sola frase legible; empieza a preparar el siguiente golpe mientras el ojo termina de leer el anterior.
3. **Un solo lugar de lectura (*One place to read*):** una sola línea óptica centrada o encima de la acción (1–5 palabras). Prohibido cruzar con blur un titular nuevo encima del viejo (doble visión).
4. **Separar los relojes (*Separate the clocks*):** luz, velocidad, foco y siguiente escena tienen picos desfasados; que no arranque y frene todo en el mismo cuadro.
5. **Storyboard de 5 cuadros en transiciones difíciles:** antes de renderizar un empalme complejo, valida *inicio → velocidad pico → costura oculta → primera lectura nueva → cola en movimiento* (incluyendo el cuadro ocluido).
6. **Música antes de cerrar imagen:** en *launch films* al *beat*, audiciona 2 pistas a igual loudness y corta contra el pulso antes de pulir detalles.

### 8 mecánicas físicas de transición (mapeadas a EffectCraft y HyperFrames)

| Mecánica | Qué hace (60 fps) | Dónde ejecutarla mejor |
| :--- | :--- | :--- |
| **1. Advancing Matte** | Una máscara que avanza a través del cuadro con un acento corriendo justo delante; la escena nueva asienta mientras el borde sale | **EffectCraft** (track matte + blur óptico) · **HyperFrames** (`clip-path` + `AM.cameraWhip`) |
| **2. Open a Seam** | Abre una grieta medida (~`10` frames) dentro de una frase o UI; el producto entra ya enfocado dentro y separa ambos lados | **HyperFrames** (flex/grid + `AM.ease.expo`) · **EffectCraft** |
| **3. Resolution Cut** | El elemento saliente pierde detalle/se comprime a bloques gruesos (~`7` frames) y la escena nueva recupera nitidez en `8–12` frames | **EffectCraft** (mosaic/blur expresivo) · **HyperFrames** (canvas/shader) |
| **4. Staggered Bands / Columns** | Columnas o filas relacionadas arrancan con desfase de frames; el recorrido más largo ocurre a máximo *motion blur* y aterriza en `16–30` frames | **EffectCraft** (motion blur óptico real) · **HyperFrames** (`AM.directionalBlur`) |
| **5. Ink / Material Transfer** | Suelta materia/color desde una silueta, viaja una distancia corta y resuelve con precisión en la nueva forma en `18–30` frames | **EffectCraft** / **HyperFrames** Canvas (`AM.arcTravel` + `AM.sharedMorph`) |
| **6. Overlapping Rack Focus** | El siguiente grupo arranca su enfoque antes de que el plano anterior termine de asentarse | **EffectCraft** (camera lens blur) · **HyperFrames** (`AM.rackFocus`) |
| **7. Light on Contact** | Al producirse el toque/clic, la luz o reflejo responde al instante y decae suavemente durante `10–18` frames mientras sigue la acción | **EffectCraft** (luz especular real) · **HyperFrames** (`AM.lightSweep` en `press`) |
| **8. Scale & Depth Dive** | Salto dramático de escala (`1× → 3×` macro o cámara 3D zambulléndose en la pantalla) para romper la planitud del plano medio constante | **EffectCraft** (cámara 3D real) · **HyperFrames** (`parallax-device-dive` / `vfx-iphone-device`) |
