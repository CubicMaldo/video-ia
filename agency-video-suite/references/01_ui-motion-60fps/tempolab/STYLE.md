# Análisis de estilo: @tempolabb (`tempo lab`)

> **Método (2026-12-22):** inspección directa en navegador (`youtube.com/@tempolabb/videos`, `@tempolabb/shorts` y 6 videos clave) + descarga de 19 miniaturas HD (`maxresdefault.jpg` desde `i.ytimg.com`) + 2 mosaicos generados con `ffmpeg` en local.
> - **Motivo del método:** `yt-dlp` anónimo respondió `Sign in to confirm you're not a bot` en YouTube; no se evadió el control ni se usaron cookies.
> - **Muestra profunda (6 videos):** `OAMVCyAEj78` (Pixel Reveal, 7,665 vistas) · `4h8okCtylf8` (Flows Agent, 293) · `pxLhQm0jlPE` (InVideo, 276) · `QEgu4twzU58` (Meshy.ai, 388) · `dj4aCy7EJGI` (12 s SaaS promo, 505) · `v5rTMzcu-bg` (#1 Talking Head, 38,391).
> - **Límites explícitos:** no se escuchó el audio ni se midió loudness EBU R128 ni detección automática de cortes (`scene > 0.18`). Todo comentario sobre ritmo proviene de inspección visual de beats por timestamp y capítulos. No se descargaron MP4 de terceros.

---

## 1. El canal en cifras

| Campo | Dato observado (`2026-12-22`) |
| :--- | :--- |
| Canal / handle | `tempo lab` (`@tempolabb`) |
| Suscriptores | `1.89 K` |
| Videos totales | `19` (`10` en Videos + `9` en Shorts) |
| Vistas totales del canal | `64,901` |
| Ubicación / alta | Canadá · `28 oct 2026` |
| Stack declarado | Adobe After Effects (`Motion 4`, `Flow`, `Deep Glow 2`) + Premiere Pro |
| Contacto / comunidad | Discord · Telegram · Instagram `@tempolabb` |

### 1.1 Pestaña Videos (10 de 10, ordenados por vistas)

| # | Video | Duración | Vistas | Likes | Fecha | Rol en referencias |
| :- | :--- | :--- | ---: | ---: | :--- | :--- |
| 1 | [How to Edit Talking Head Videos in This Trending Style](https://www.youtube.com/watch?v=v5rTMzcu-bg) | `19:20` | `38,391` | `992` | `2026-11-30` | Packaging antes/después + texto detrás del sujeto + mosaic tracking |
| 2 | [From Raw Clip to Polished Talking Head Edit](https://www.youtube.com/watch?v=raUJgTCueTg) | `24:11` | `~12,000` (`12 k`) | — | ~hace 2 sem. | Captions + tarjeta 9:16 con énfasis en una palabra (`price.`) |
| 3 | [SaaS Animation in After Effects \| Pixel Reveal + 2 More Effects](https://www.youtube.com/watch?v=OAMVCyAEj78) | `19:47` | `7,665` | `336` | `2026-12-14` | **Referente principal SaaS**: stepped box, cards apiladas, globo, trim paths, pixel wipe |
| 4 | [This Editing Style Is All Over Reels](https://www.youtube.com/watch?v=7qcZ06UPIsE) | `24:49` | `~5,100` (`5.1 K`) | — | ~hace 1 día | Contraejemplo de paleta saturada/ruidosa para B2B |
| 5 | [saas animation +sfx +project file](https://www.youtube.com/watch?v=dj4aCy7EJGI) | `0:13` | `505` | `7` | `2026-10-31` | Micro-reel `12 s` (3 beats) + mask reveal tipográfico |
| 6 | [How I Edit SaaS Promo Videos \| Meshy.ai Showcase](https://www.youtube.com/watch?v=QEgu4twzU58) | `0:28` | `388` | `11` | `2026-11-27` | Wipe vertical lime → UI oscura + viewport 3D con HUD técnico |
| 7 | [I Recreated a Beautiful SaaS Animation in After Effects](https://www.youtube.com/watch?v=4h8okCtylf8) | `0:41` | `293` | `11` | `2026-11-10` | **Mejor craft visual SaaS**: card frosted sobre foto real + log de agente + rueda de modelos |
| 8 | [This is how InVideo hired me! 🤯saas animation](https://www.youtube.com/watch?v=pxLhQm0jlPE) | `0:39` | `276` | `10` | `2026-11-05` | Split caos/timeline → dark mode → abanico de agentes → bento multiplayer |
| 9 | [Great motion design and saas explaine +Sfx +project file](https://www.youtube.com/watch?v=CPGdM4UM6-E) | `0:18` | `260` | — | ~hace 1 mes | Contraejemplo de miniatura y copy (erratas `explaine`, `Storyeller`) |
| 10 | [I Spent 4 Hours Making This Mac vs Windows Animation](https://www.youtube.com/watch?v=U8Q5U_TOm5U) | `0:21` | `114` | — | ~hace 1 mes | Contraejemplo de showcase sin packaging (`VS` genérico) |

*(Ratio likes/vistas medido en muestra: `OAMVCyAEj78` `4.38%`, `4h8okCtylf8` `3.75%`, `pxLhQm0jlPE` `3.62%`, `QEgu4twzU58` `2.84%`, `v5rTMzcu-bg` `2.58%`, `dj4aCy7EJGI` `1.39%`.)*

### 1.2 Pestaña Shorts (9 de 9)

| # | Short | Vistas | Visual en miniatura |
| :- | :--- | ---: | :--- |
| 1 | [Let's make it pay !](https://www.youtube.com/shorts/-d2sb3OubEA) | `359` | Card limpia 9:16 + headline `"Get quality edits"` + 3 cards rotadas + cursor |
| 2 | [Why nobody is watching your videos.](https://www.youtube.com/shorts/o27thlp9RG4) | `326` | Card 9:16 oscura con frase protagonista `"price."` |
| 3 | [SaaS animation for meshy.ai](https://www.youtube.com/shorts/ocOQ8JLr9A8) | `264` | Collage 2×2 de portfolio (`Usa`, `price.`, `TL.`, `5 Tips`) |
| 4 | [Windows or Mac: Which is better for editing?](https://www.youtube.com/shorts/d-HUKTbTS9k) | `126` | Monitor AE en cuarto oscuro con LED azul |
| 5 | [Saas motion graphic](https://www.youtube.com/shorts/7G9OvSyY3OA) | `120` | Monitor AE en cuarto oscuro con LED verde + `"manually\|"` |
| 6 | [If u need project file check the channel](https://www.youtube.com/shorts/1zg264zCaAM) | `89` | Monitor AE en cuarto oscuro con LED rojo (logo `TL.`) |
| 7 | [if you need free project file](https://www.youtube.com/shorts/ou28xlVY_dQ) | `87` | Monitor AE en cuarto oscuro (frame zapato `4h8okCtylf8`) |
| 8 | [if u need a +project file, just comment below](https://www.youtube.com/shorts/wfitnoNhFtg) | `83` | Monitor AE en cuarto oscuro (laptop `dj4aCy7EJGI`) |
| 9 | [your vison, our edits](https://www.youtube.com/shorts/OhGSTHrNl4A) | `63` | Split personaje + timeline AE (errata `"I can fixed..."`) |

---

## 2. Miniaturas y *packaging* (hallazgo principal del canal)

Mosaicos locales: [thumbs-mosaic-videos.jpg](thumbs-mosaic-videos.jpg) · [thumbs-mosaic-shorts.jpg](thumbs-mosaic-shorts.jpg).

| Tipo de miniatura | n | Rango de vistas | Mediana | Patrón |
| :--- | :-: | :--- | ---: | :--- |
| **Tutorial con *packaging* diseñado** | 4 | `~5,100 – 38,391` | `~9,833` | Titular de 2–3 palabras + prueba visual (card 9:16 o split antes/después) + señal de formato (`Tutorial`, `SaaS Tutorial`, `Ae`) |
| **Frame suelto / showcase sin *packaging*** | 6 | `114 – 505` | `~284` | Sin promesa clara ni contraste de lectura (`ideas`, `TL.` sobre naranja, `VS`, playhead recargado) |

**Lectura accionable:** dentro del mismo canal, el *packaging* explica **~35×** de diferencia en mediana (`~9,833` vs. `~284`), incluso cuando el *craft* interno de `4h8okCtylf8` o `pxLhQm0jlPE` es superior. En Shorts ocurre lo mismo: las 2 piezas con **UI/composición 9:16 limpia** (`359` y `326`) superan en **~3–4×** a los planos del monitor con LEDs RGB en cuarto oscuro (`83–126`).

---

## 3. Catálogo de mecánicas de UI Motion (adaptables a HyperFrames / `agency-kit`)

### 3.1 Curvas de easing observadas (`OAMVCyAEj78`)
- **UI / cámara / cards (`Flow`):** `cubic-bezier(0.00, 0.80, 0.18, 1.00)` — entrada explosiva, desaceleración larga y sedosa (encaja con el piso *ease-out* de `IMPECCABLE-VIDEO-FLOOR.md`).
- **Wipe / transición de mosaico pixel:** `cubic-bezier(0.79, 0.00, 0.19, 0.99)` — arranque/freno simétrico para barridos geométricos.

### 3.2 Piezas y beats clave con timestamps

| Mecánica | Origen | Beat / descripción visual | Uso directo en `agency-video-suite` |
| :--- | :--- | :--- | :--- |
| **Stepped box + corner handles** | `OAMVCyAEj78` `0:12` | Caja rectangular se abre en pasos discretos con 4 esquinas/handles de acento para revelar titular limpio. | Reutilizar con `.k-crop` y un solo acento `var(--k-signal)` en lugar de lima brillante. |
| **Stacked cards + highlight por palabra** | `OAMVCyAEj78` `0:15` | 3 cards apiladas entran en cascada dentro de L-brackets; texto palabra por palabra con bloque de color tras la palabra clave (`days`, `across`). | Auditorías de 3 errores/pruebas; compatible con `.k-hl` de `kit.css`. |
| **Pixel / ASCII mosaic wipe** | `OAMVCyAEj78` `0:26`, `16:54–19:46` | Barrido de bloques cuadrados + matriz ASCII monocroma para pasar de fondo claro a oscuro y revelar marca/logo. | Transición firma en cambios de bloque (p. ej. "antes" → "después"), **sin halo ámbar**. |
| **Trim-path converging connectors** | `OAMVCyAEj78` `14:55–16:54` | 3 pills (`Fund`, `Investors`, `KYC`) convergen por trazos curvos finos hacia una línea única de resultado. | Diagramas de embudo/arquitectura B2B **sin `Deep Glow 2`** (solo trazo limpio). |
| **Card de agente frosted sobre foto real** | `4h8okCtylf8` `0:15–0:21` | Lienzo `#E6E6E6`, foto real redondeada a la derecha y card `Flows Agent` superpuesta al borde izquierdo con *blur* óptico direccional, chip `@imagen` y botón `↑`. | Demos SaaS/IA cuando hay fotografía real detrás (el *blur* tiene función óptica). |
| **Log de construcción + rueda de modelos** | `4h8okCtylf8` `0:08`, `0:29–0:32` | Líneas de estado alineadas a la izquierda que suben + pills de etiqueta; luego card de audio (`▶ 0:06`, dropdown negro `Run ⌄`) + selector vertical de opciones. | Explicar procesos de automatización/CRM/agentes sin muros de texto. |
| **Word-by-word blur-to-sharp** | `pxLhQm0jlPE` `0:10`, `0:20`, `0:30` | Cada palabra pasa de `blur` leve + baja opacidad a foco nítido en secuencia corta. | Subtítulos/revelaciones cortas en dark/light mode (moderar duración para no cansar). |
| **Pivote light ↔ dark en 1 corte** | `pxLhQm0jlPE` `0:02` → `0:10` → `0:30` | Abre en blanco (caos de archivos/timeline), corta a negro (marca + demo chat/inspector), vuelve a blanco (agentes + bento multiplayer). | Excelente estructura para *before/after* y demos `30–45 s`. |
| **Pila curvada de pills (roles)** | `pxLhQm0jlPE` `0:30` | Columna derecha con pills en abanico vertical (avatar geométrico 2 puntos + nombre + rol). | Presentar módulos de un SaaS o pasos del equipo sin grillas genéricas de tarjetas. |
| **Bento multiplayer con cursores vivos** | `pxLhQm0jlPE` `0:35` | Foto real de equipo a todo ancho con cursores animados y etiquetas cortas + 2 tiles inferiores. | Prueba visual de colaboración/dashboard en cierre de demo. |
| **Antes/después vertical + bezier** | `v5rTMzcu-bg` `0:02` + thumb | Dos frames 9:16 (crudo pequeño vs. final grande) unidos por una curva fina + brackets de esquina. | Base directa para miniaturas de auditorías y rediseños de landings. |
| **Typography track-matte mask** | `dj4aCy7EJGI` `0:09` | Titular geométrico grueso sobre blanco rellenado con la escena anterior (track matte dentro de las letras). | Cierre limpio `2–3 s` para micro-reels de `12–20 s`. |
| **Cursor táctil sobre palabra/card** | `dj4aCy7EJGI` `0:06`, `QEgu4twzU58` `0:02` | Mano pixel/vector outline haciendo clic o agarrando una card o palabra protagonista (`ideas`). | Micro-interacción simple y legible sin voz (`agency-screen-demo`). |
| **Wipe de barra vertical → viewport 3D** | `QEgu4twzU58` `0:08`, `0:24` | Barra de acento barre hacia la derecha y abre interfaz oscura técnica (panel de métricas `Faces / Vertices` sobre modelo). | Patrón útil para demos de producto con datos reales (`facts.md`). |

### 3.3 Capítulos verificados (referencia de estructura tutorial)
- **`OAMVCyAEj78` (`19:46`):** `00:00` Preview · `00:32` Stepped Box · `06:06` Text Reveal · `07:18` Card Reveal & Track Mattes · `07:57` Word-by-Word Text · `11:54` Rotating Globe · `14:55` Trim Paths & Moving Glow · `16:54` Pixel Logo Reveal.
- **`v5rTMzcu-bg` (`19:19`):** `0:00` Masking · `0:46` Tracking · `2:30` Text & glass · `4:33` Glass styling · `7:17` Ring · `10:08` Data lines · `14:49` Sync · `17:42` Final glow.

---

## 4. Filtro Anti-Slop (`IMPECCABLE-VIDEO-FLOOR.md`)

### Qué **SÍ** adoptar
- **Ritmo corto y limpio por beat:** `12 s` / `3–4 s` por escena (`dj4aCy7EJGI`), `28–41 s` / `4–5` bloques distintos (`QEgu4twzU58`, `pxLhQm0jlPE`, `4h8okCtylf8`).
- **Producto o demo en los primeros 0–3 s:** en `v5rTMzcu-bg` el antes/después aparece ya en `0:02`; en `pxLhQm0jlPE` el dolor de timeline aparece en `0:00–0:02`.
- **Contraste claro/oscuro por intención**, cards con buen aire y **máx. 1 palabra o frase acentuada** por beat.
- **Curva `cubic-bezier(0.00, 0.80, 0.18, 1.00)`** para transiciones de UI.

### Qué **NO** adoptar (bloqueos del piso Anti-Slop / tono B2B)
- **Halos/glows con offset 0 y `Deep Glow 2`:** bordes amarillos neón (`raUJgTCueTg`), halo ámbar en píxeles (`OAMVCyAEj78`), línea de playhead con glow azul (`pxLhQm0jlPE`), viñeta roja radial (`7qcZ06UPIsE`). En nuestro kit solo sombra real con offset o borde/color plano.
- **Fondos tipo "Bliss" / cielo nostálgico o estética de meme** (`QEgu4twzU58`, `dj4aCy7EJGI`): sirven para demos creativas consumer/AI, pero no para vender webs B2B o clínicas/PYMEs serias.
- **Erratas y descuido en mockups UI:** `"refrencel"` (`4h8okCtylf8`), `"Visual Storyeller"` (`CPGdM4UM6-E`), `"saas explaine"` (título), `"I can fixed..."` (Short `OhGSTHrNl4A`). En QA (`video-jury`) todo texto en pantalla se revisa letra por letra.
- **Mezclar demasiadas fuentes/estilos** (`7qcZ06UPIsE` o script cursivo + sans + condensed en `raUJgTCueTg`). Mantener **máx. 2 fuentes fijas** por canal.
- **Grabación de monitor en cuarto oscuro con LEDs RGB** como portada/Short (`83–126` vistas).

---

## 5. Relación con el piloto `episodes/test-01/` (sin fijar tokens definitivos aún)

- El piloto actual en `assets/hud-templates/agency-kit/assets/kit.css` usa: **`Bricolage Grotesque` + `JetBrains Mono`**, fondo grafito `#202326`, tiza `#EFF1F3` y acento señal `#E0401F` (con `.k-crop`, `.k-hl`, `.k-browser`).
- `@tempolabb` **valida la dirección estructural** del kit (paleta sobria oscuro/claro + 1 acento puntual, esquinas de encuadre, highlight tras palabra clave, UI cards limpias, curva expo-out).
- **Decisión pendiente del usuario:** mantener el rojo señal `#E0401F` de `test-01` o evaluar una alternativa tras añadir 1–2 referentes de **producto SaaS real / auditoría web en español** (p. ej. Linear, Screen Studio, OscarRGB).

---

## 6. Siguientes pasos / pendientes de esta referencia
- Si en el futuro se obtienen MP4 locales de `OAMVCyAEj78`, `4h8okCtylf8` y `pxLhQm0jlPE`, correr medición de **cortes (`scene > 0.18`)**, **loudness EBU R128** y **audición real de SFX** (clics, whooshes, ticks) para completar la capa de sonido.
- Añadir 2ª referencia enfocada en **auditorías/rediseños antes y después en español** y **lanzamientos SaaS puros** (p. ej. Linear / Screen Studio) para cerrar los tokens definitivos en `.agents/skills/agency-style-sales/SKILL.md`.
