# Análisis de estilo: `@Daiazal`

> **Origen:** `https://www.youtube.com/@Daiazal` (31 videos largos públicos + 24 Shorts · canal `UCDwU40UxbUqcfeRitQN5dHA` · Australia)
> **Fecha de captura:** 2026-12-29
> **Método:** `yt-dlp` + `ffmpeg`/`ffprobe` en local + **escucha directa de audio y revisión visual de frames en Antigravity**:
> - **Catálogo completo:** metadatos y descripciones de los 31 largos públicos (28 de Minecraft + 2 de Halo + 1 de MMOs muertos) y 24 Shorts públicos, además de 2 mosaicos cronológicos de miniaturas (`references/daiazal/thumbs/mosaic_1.jpg`, `mosaic_2.jpg`, `mosaic_top15.jpg`).
> - **Muestra profunda audiovisual (9 largos + 4 Shorts):** `Rnaz8BveiE0` (2.49M), `mmRr6Pb3Z04` (2.45M), `BlyXq9UzPc8` (2.36M), `QdRM4xruiiM` (2.34M), `lq2ikUN77EE` (2.01M), `MlaZE6f_lw0` (1.71M), `6B1QbN5JD9I` (1.04M), `fx_zXYoQkx8` (907K), `zPkLJNahZ7w` (876K), `5RgnJXfeRM0` (235K, *The Sift* reciente) · Shorts: `arRvYczFBbg` (15.4M), `r8Uinfnm_Jo` (1.79M), `-XtQzPKDSto` (1.44M), `kucumRBhesg` (952K).
> - **Comentarios top (280 comentarios):** 35 comentarios más votados (`sort=top`) de 8 videos clave (`references/daiazal/comments_summary.txt`).
> - **Higiene:** todo el material de terceros vive en `references/daiazal/` (añadido a `.gitignore`, cero commits).

---

## 1. El canal en cifras y evolución

| Métrica | Valor (solo Minecraft, `n=28`) | Shorts (`n=24`) |
| :--- | :--- | :--- |
| Vistas totales | **38.56 M** | **24.80 M** |
| Mediana / media por video | **1,149,321** / 1,377,040 | **248,141** (top: 15.39 M) |
| Duración media | **41.7 min** | `9–84 s` |
| Frecuencia | ~1 largo al mes (2025–2026) | Irregulares (muchos reciclan la intro del largo) |

**Evolución en 4 etapas (ver descripciones + miniaturas):**
1. **Jun 2023:** Retrospectivas y glitches de Halo (`11K–48K`).
2. **Dic 2023 – Nov 2024 (pivote Minecraft):** Ensayo *Minecraft Has Lost Its Identity* (`907K`) → *Forgotten Dimension Mods* (`2.01M`) → *The (Not Very) Scary Minecraft Horror Mods* (`2.45M`). Fija el nicho: **mods de terror, oscuros, prohibidos o raros con humor seco**.
3. **2025 (estandarización):** Uploads mensuales de 32–70 min (`971K–1.78M` muy consistentes). Miniaturas Blender con Steve + gota de sudor / `?`.
4. **2026 (industrialización creativa):** Externaliza edición (`awrestudios.com` en 11 videos, `joopidge` en 2), estrena skin-mascota negra con tiras blancas diagonales y desde **Sep 2026** encarga **intros animadas por video** (`GAMGAM5000_`, `raymondbackfall`, `ProjectAlpha22`).

### Qué rinde (mediana de vistas, Minecraft `n=28`)

| Dimensión | Grupo | `n` | Mediana de vistas |
| :--- | :--- | :---: | :---: |
| **Duración** | `< 25 min` | 3 | 907K |
| | `25–40 min` | 9 | 1.01M |
| | `40–55 min` | 12 | 1.16M |
| | **`55 min+`** | **4** | **2.07M** |
| **Fórmula de título** | **`Zero Downloads`** | **3** | **2.08M** |
| | **`OG / Forgotten / Essay`** | **3** | **2.01M** |
| | **`Trying X Mods`** | **9** | **1.90M** |
| | **`Banned / Controversial / Virus`** | **4** | **1.81M** |
| | `Finding Best X` | 2 | 1.40M |
| | `Horror` (genérico) | 11 | 1.19M |
| | Pregunta (`?`) | 7 | 971K |
| **Shorts** | **Con `#animation`** | **13** | **392K** |
| | Sin `#animation` | 11 | 116K |
| | `≤ 20 s` vs `> 20 s` | 13 / 11 | **311K** vs 247K |

**Lectura clave:** no gana el terror por el susto en sí, sino la **curiosidad + escasez/morbo + nostalgia** (*"0 descargas"*, *"baneado"*, *"hecho por una secta"*, *"mods OG de hace 16 años"*), siempre empaquetado en videos largos (40–77 min).

---

## 2. Miniaturas (3 fórmulas medidas en `mosaic_1.jpg` / `mosaic_2.jpg`)

| Fórmula visual | `n` | Mediana | Características |
| :--- | :---: | :---: | :--- |
| **Fondo claro plano + texto pixel blanco + flecha roja curva** *(2026)* | 6 | **2.21M** | Cielo azul/pasto vanilla diurno, **1–3 palabras** en fuente pixel blanca con contorno negro grueso (`0 Downloads`, `BANNED`, `Waste of Money?`, `16 Years Old`, `made by a CULT`), **1 flecha roja curva**, 1 mob absurdo/raro a la derecha. Lectura en `<0.2 s` en móvil. |
| **Steve + gota de sudor / `?`** *(2025)* | 10 | 1.20M | Render estilo Blender oscuro con monstruo acechando o split `BEST / SLOP`. |
| **Atmosférica oscura con mascota (sin texto)** *(2026)* | 6 | 956K | Skin negra con tiras blancas diagonales frente a criatura gigante u objeto brillante (smiley amarillo, farol). Muy estética, pero **menos del doble** de vistas que la fórmula de flecha roja. |

> **Excepción importante:** `5RgnJXfeRM0` (*Shouldn't Exist*, `235K` a 12 días de subirse) usa la fórmula ganadora pero recibió fuerte rechazo en comentarios por **mods hechos con IA** (ver sección 8).

---

## 3. Intros y animaciones (su mayor diferenciador)

El sello de Daiazal es combinar **un host 2D minimalista ultra-reutilizable** con **skits de apertura animados** (muchas veces reutilizados como Shorts):

### A. El avatar-host 2D ("silueta negra con contorno blanco")
- Personaje minimalista negro relleno con **borde blanco grueso pixelado** y **cara de espiral** (guiño a Aperture Science, detectado por su audiencia en `BlyXq9UzPc8`).
- **Dos usos:**
  1. **Host sentado en un bloque** (mesa de crafteo, tronco o borde de agua) sobre un **fondo de Minecraft desenfocado o escénico** (Lush Cave, aldea, Beta 1.4, Ancient City). Opera con ~10–15 poses repetidas (señalar, encogerse de hombros, contar con los dedos, mano al mentón). Costo bajísimo, presencia constante.
  2. **Silueta de cuerpo entero en acción** (estilo rotoscopia / *shitpost* cómico exagerado, incluso con anatomía caricaturesca) pegada **encima de gameplay real de Minecraft** o hasta metraje real (`r8Uinfnm_Jo`).
- **Evolución de la intro (primeros 15–30 s):**
  - *Propia 2D (hasta mid-2026, ej. `Rnaz8BveiE0`, `mmRr6Pb3Z04`):* skit corto que **se recicla íntegro como YouTube Short** (`Rnaz8BveiE0 0:00–0:29` = Short `kucumRBhesg`, `952K` vistas).
  - *Encargada a animadores (desde Sep 2026):*
    - **`GAMGAM5000_`** (`QdRM4xruiiM` *Controversial Mods*, `5RgnJXfeRM0` *The Sift*): **3D Blender cinematográfico** (catedral ajedrezada con bloque morado brillante + figuras rojas; sala de juntas de Mojang con ejecutivo tirando empleados por la ventana por pedir "NEW DIMENSION").
    - **`ProjectAlpha22`** (`BlyXq9UzPc8` *OG Mods*): **2D rotoscopiada hiper-dinámica** sobre aldea/playa con sticker irónico `"RTX ON"`.
    - **`raymondbackfall`** (`6B1QbN5JD9I`, `zPkLJNahZ7w`): **2D trazo blanco expresivo** sobre gameplay real (caer del cielo, teléfono dibujado leyendo descripción absurda, explosión PNG instantánea, flecha `"dumb idiot"` garabateada en pantalla).

### B. Patrones visuales de edición (observados en `intro60.jpg`)
1. **Triple split vertical de preview** (`BlyXq9UzPc8 0:10–0:14, 0:58`; `QdRM4xruiiM 0:24`): 3 franjas verticales lado a lado adelantando los mods del video.
2. **Tarjetas de capítulo cómic/pixel sobre fondo borroso** (`PORTAL GUN` morado inclinado, `LAND CRAFT` rojo/negro, `MINECRAFT NUKE MODS` con fuego, `MIRROR HORROR PROJECT` magenta/cyan, `LEVEL 0` pixel blanco).
3. **Evidencia UI al lado del host sentado:** tarjetas de CurseForge apiladas (`mmRr6Pb3Z04 0:42–0:48`), capturas de Reddit/Wiki (`5RgnJXfeRM0 0:20` con la silueta *pisando delante* de la wiki), comentarios reales de YouTube (`BlyXq9UzPc8 0:38–0:46`).
4. **Números/rúbricas gigantes sin caja:** `10,000` → `ZERO` (`Rnaz8BveiE0 0:46–0:48`); criterios de evaluación en pantalla sobre fondo morado con trama halftone (`EXPLOSION COOLNESS` / `EXPLOSION DEVASTATION`, `MlaZE6f_lw0 0:50–0:56`).
5. **Zoom a UI nativa de Minecraft como remate:** chat `Mirror joined the game` o action bar `Eat It` (`6B1QbN5JD9I 0:32, 0:40`).
6. **UI falsa estilo MS-Paint en gags:** página falsa de CurseForge `"SUPER SCARY!! I WILL SCARE YOU!! · 0 DOWNLOADS"` (`Rnaz8BveiE0 0:08–0:10`), hoja de doxing falso de *Breaking Bad* (`arRvYczFBbg 0:12`), diagrama de cerdo estirándose a Creeper (`fx_zXYoQkx8 0:50–0:58`).
7. **Doble capa en videos modernos (`zPkLJNahZ7w`):** intercala voz en off guionada (host sentado) con clips reales de stream/gameplay (chat de Twitch visible en esquina inferior derecha).

---

## 4. Estructura, temas y cómo los aborda

### Estructura fija del arranque (0:00–1:00)
| Tramo | Función | Ejemplo real |
| :--- | :--- | :--- |
| **`0:00–0:22`** | **Skit animado (cold open)** | Encarna la premisa en 1 chiste visual. **Doble uso:** se sube aparte como Short. |
| **`0:22–0:48`** | **Tesis + escalada en 3** | *"From devs banning specific users... to starting full-on doxxing campaigns"* (`QdRM4xruiiM`); *"10,000 downloads all the way to zero"* (`Rnaz8BveiE0`). |
| **`0:48–0:56`** | **CTA cómico corto (< 6 s)** | *"If you don't subscribe, I'll cry"* / *"eat 250 nuggets on stream"*. |
| **`0:56–1:00`** | **Bumper + Título gritado** | Voz robótica/TTS anunciando categoría (`"10,000 downloads mod —"`) + tarjeta de título + salto inmediato al Mod #1. |

### Cómo aborda los temas (diferenciador narrativo)
1. **Historia/drama/contexto ANTES del gameplay:** no entra picando madera; primero cuenta qué pasó en Reddit/CurseForge, quién lo creó, por qué se baneó o qué decía su descripción. Eso engancha incluso a quien no juega Minecraft.
2. **Estructura escalonada/comparativa:** de `10,000` a `0` descargas, *beta 1.4 → versión clásica → versión moderna*, *OG vs remake*, o ranking de explosividad/calidad.
3. **Respeto sincero al esfuerzo real + crítica honesta al diseño:** elogia cuando un mod de 0 descargas tiene moderación (`Lucas`), se ríe de los *dwellers* copypasteados (*"power fantasy edgy"*) y demuestra mecánicas con humor (ej. bloquear a un monstruo imparable con un **bote de roble**).
4. **Sponsor ligero y temprano o tras el hook:** mención de 5 s al inicio (*"sponsored by Wynncraft, more on them later"*, `QdRM4xruiiM 0:26`) o corte limpio tras las reglas (`mmRr6Pb3Z04 1:56`).
5. **Outro de `< 15 s`:** sin resúmenes eternos; redirige a la serie de Patreon/miembros y corta a música limpia (`Rnaz8BveiE0` últimos 15 s).

---

## 5. Humor y gags (verbales, visuales y sonoros)

### Gags verbales (humor seco / australiano, sin gritar gratis)
1. **Anticlímax deadpan tras jumpscare:** monstruo grita a todo volumen → silencio → *"Oh. That was it?"* (`mmRr6Pb3Z04 0:27`).
2. **Lectura literal de descripciones mal escritas:** lee inglés roto de CurseForge con voz épica solemne → *"sounds like the most bone-chilling, genre-defining gem"* (`Rnaz8BveiE0 0:48–1:05`).
3. **Autorroast entre "yo en vivo" y "yo en voz en off":** clip en vivo entrando en pánico → *"Oh silly me from the past, of course there isn't anything you could have done"* (`mmRr6Pb3Z04 11:14`).
4. **Humor de internet / absurdo seco:** *"started on Reddit, because of course it did"* (`QdRM4xruiiM 1:47`); *"SLOP! Dude I love slop!"* (`zPkLJNahZ7w 1:14`).
5. **Falsa humildad / honestidad desarmante:** *"I'm not gonna pretend like I know anything about Tinker's Construct..."* (`QdRM4xruiiM 1:21`).
6. **Sátira meta del género de terror:** en `arRvYczFBbg` (15.4M), los sustos ya no funcionan → el monstruo saca su **doxing falso de Breaking Bad** (`DOB 13/06/1645`, dirección de Albuquerque) → **sub-bass boom**.

### Gags visuales recurrentes
1. **Flashbang + esqueleto PNG instantáneo** (`Rnaz8BveiE0 0:26–0:28` / `kucumRBhesg`).
2. **Postura de muerte tipo *Family Guy*** con charco de sangre cartoon tras fallar un ataque con cuchillo (`-XtQzPKDSto 0:19–0:22`).
3. **Rotoscopia de meme deportivo/viral** (`r8Uinfnm_Jo` 1.79M: pegado sobre Ja Morant haciendo un mate con la bola smiley).
4. **Etiquetas garabateadas en pantalla** (`"dumb idiot"` con flecha al propio avatar, `zPkLJNahZ7w 0:28`).
5. **Chiste orgánico de comunidad ("CAKE"):** contorno exageradamente musculoso/glúteos de la silueta 2D. No se explica nunca en voz, pero **genera miles de comentarios en cada video** (incluso en videos donde no aparece!).

---

## 6. Sonido, música y métricas medidas

### A. Mediciones reales (`loudnorm` en clips + `scene > 0.25` primer minuto + `.vtt`)

| ID | Formato / Tema | Dur. | `LUFS` | `LRA` | `TP*` | Cortes 1er min | Plano medio / med. (1m) | Pal./min |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Rnaz8BveiE0` | Largo · 0 Downloads #1 (2.49M) | `24.2 m` | `-13.2` | `4.4` | `+4.2` | 15 | `3.75 s` / `3.0 s` | `188` |
| `mmRr6Pb3Z04` | Largo · Horror Mods (2.45M) | `61.9 m` | `-13.9` | `7.0` | `+3.9` | 4 | `12.0 s` / `11.5 s` | `184` |
| `BlyXq9UzPc8` | Largo · OG Mods (2.36M) | `77.0 m` | `-13.7` | `2.2` | `+2.6` | 13 | `4.29 s` / `2.5 s` | `230` |
| `QdRM4xruiiM` | Largo · Controversial (2.34M) | `48.7 m` | `-13.3` | `2.6` | `+3.2` | 12 | `4.62 s` / `3.0 s` | `196` |
| `6B1QbN5JD9I` | Largo · 0 Downloads #3 (1.04M) | `41.8 m` | `-13.7` | `3.3` | `+2.1` | 13 | `4.29 s` / `2.5 s` | `227` |
| `zPkLJNahZ7w` | Largo · Backrooms (876K) | `28.5 m` | `-14.1` | `6.1` | `+2.6` | 14 | `4.00 s` / `3.0 s` | `187` |
| `5RgnJXfeRM0` | Largo · The Sift (235K) | `43.7 m` | `-15.3` | `6.5` | `+3.4` | 17 | `3.33 s` / `2.0 s` | `230` |
| `lq2ikUN77EE` | Largo 2024 · Dimensions (2.01M) | `25.9 m` | `-16.3` | `3.3` | `+2.0` | 8 | `6.67 s` / `7.0 s` | `199` |
| `fx_zXYoQkx8` | Ensayo 2023 · Identity (907K) | `11.4 m` | `-16.2` | `5.8` | `+2.2` | 21 | `2.73 s` / `2.5 s` | `166` |
| `arRvYczFBbg` | Short · Horror 2025 (15.4M) | `15.5 s` | `-15.1` | `5.8` | `+1.8` | 3 (en 15 s) | `3.88 s` / `8.0 s` | — |
| `-XtQzPKDSto` | Short · Avg Horror (1.44M) | `23.5 s` | `-15.3` | `11.7` | `+1.9` | 2 (en 23 s) | `7.84 s` / `2.0 s` | — |
| `r8Uinfnm_Jo` | Short · Verity Ball (1.79M) | `8.7 s` | `-14.3` | `2.4` | `+1.1` | 5 (en 8.7 s) | `1.46 s` / `1.0 s` | — |
| `kucumRBhesg` | Short · Promo 0 Downloads (952K) | `30.9 s` | `-15.2` | `16.3` | `+2.0` | 8 (en 31 s) | `3.43 s` / `2.5 s` | — |

*\*TP medido tras re-codificar clip AAC→MP3, que suele sumar +0.5–1.5 dB, pero incluso descontándolo el máster comercial/gritos en sus videos va caliente. **No copiar TP:** mantener `tools/qa-export.ps1` (`≤ -1.0 dBTP`).*

**Lectura de ritmo:**
- **Más respirado que @dimaxxing:** `12–15 cortes/min` en el primer minuto (plano mediano **`2.5–3.0 s`**, con picos de ensayo a 21/min y intros largas teatrales a 4–8/min).
- **Voz:** `184–230 pal./min` (se aceleró ligeramente en 2026 con editores externos, frente a `166 pal./min` del ensayo de 2023).
- **Loudness maduro:** pasó de `-16.3 LUFS` (2023–2024) a **`-13.2` a `-14.1 LUFS`** constantes (2025–2026).

### B. Música y sound design (verificado de oído directo)
1. **Contraste musical como arma cómica:**
   - **Explicación / host sentado / drama de mods:** cama **alegre, rebotona y nostálgica estilo videojuego retro/indie** (piano/synth ligero tipo *C418 / Wii / Nintendo / indie cozy*). Hablar de un dev que crea malware con música de juego tierno multiplica el humor seco.
   - **Intro de terror o tensión:** drone oscuro / órgano / pisadas en cueva → **corte a silencio total (`0.3–1.0 s`)** → susto o chiste deadpan.
   - **Gameplay en vivo:** **apaga la música** para que respiren el audio real del mod, pasos y reacciones; la vuelve a subir solo en resúmenes de voz en off.
   - **Créditos musicales verificados en descripciones:** `C418 - Aria Math`, `C418 - Flake`, `The Soundlings - System Corruption` (YouTube Audio Library). *(En los videos actuales usa OST variado de videojuegos sin acreditar en descripción — **nosotros solo usamos música libre/licenciada** para evitar Content ID).*
2. **Capas SFX en intros animadas:** golpes secos/bofetadas (`arRvYczFBbg`), campanita brillante en *"hidden gems"* (`6B1QbN5JD9I`), explosión/sub-bass drop en tarjetas y remates (`arRvYczFBbg`, `zPkLJNahZ7w`), *flashbang ringing* (`Rnaz8BveiE0`), grito agudo cartoon al caer por la ventana (`5RgnJXfeRM0`), cronch exagerado de comida y ráfaga de puñetazos anime (`-XtQzPKDSto`), **locutor robótico/TTS** de capítulo (`"10,000 downloads mod — ..."`).

---

## 7. Voz de la audiencia (280 comentarios top en 8 videos)

| Hallazgo en comentarios | Evidencia real (likes entre corchetes) | Qué nos dice |
| :--- | :--- | :--- |
| **1. Rechazo a la sobre-edición "tipo MrBeast"** | `BlyXq9UzPc8` `[1,900]`: *"more modern without being budget mrbeast"*; `[399]`/`[395]`: aplauden que el editor bajó el ritmo tras quejas del video anterior. `lq2ikUN77EE` `[618]`: *"no yelling, no ultra fast paced... just this calmness"*. | **Regla de oro:** en videos largos de mods/ensayos, **cortar de más rompe la vibra**. Calma + humor seco > frenetismo artificial. |
| **2. Las intros animadas son lo favorito del público** | `QdRM4xruiiM` `[8,900]`: *"Holy budget increase"*. `BlyXq9UzPc8` `[6,700]`: *"Animation budget through the roof"*; `[1,200]`: *"literally my favourite part"*. `arRvYczFBbg` `[3,800]`: *"Minecraft YouTubers aren't supposed to have this amount of production quality"*. | Invertir esfuerzo de animación en los **primeros 15–25 s** paga el mayor dividendo percibido de marca. |
| **3. Inside joke recurrente ("CAKE")** | `arRvYczFBbg` `[14,000]`, `[5,600]`, `[5,000]`; `QdRM4xruiiM` `[8,400]`: *"New cake just dropped"*; `5RgnJXfeRM0` `[1,000]`: *"No cake in the intro 😔"*. | Un rasgo absurdo pero inofensivo en el avatar crea **lore comunitario gratis** que empuja comentarios en cada subida. |
| **4. Backlash furioso contra mods "vibecoded" / IA** | `5RgnJXfeRM0` (*The Sift*, `235K`): **9 de los 15 comentarios top** denuncian que los mods mostrados usan código/texturas/sonidos generados con IA (`[501]`, `[378]`, `[249]`, `[233]`). | **Alerta crítica para nuestros episodios de mods/The Sift:** jamás reseñar un mod con pinta de IA sin revisarlo antes (o denunciarlo explícitamente). Mantener texturas/sonidos reales del juego. |
| **5. Detalles nostálgicos y honestidad atraen a los propios devs** | `BlyXq9UzPc8` `[7,500]`: *"using chests to review stuff from mods got me teary eyed"*. Los autores de *Dimensional Doors* (`[4,100]`) y *Vita Carnis* (`[7,200]`) comentan en los videos. | Pequeños gestos *in-universe* (revisar ítems en cofres, dar crédito justo al creador) generan autoridad real y conversación profunda. |
| **6. Humor de contraste "mecánica simple vs boss edgy"** | `mmRr6Pb3Z04` `[17,000]` y `[7,400]`: *"completely incapacitated by a boat"*. `[10,000]`: construir la casa de *Family Guy* dio más miedo que los mods. | El público ama ver **cómo se rompe una premisa solemne con lógica vanilla** (un bote de roble, una casa meme). |

---

## 8. Qué adopta `minecraft-video-suite` (comparado con `@dimaxxing` y `@skitlessq`)

| Eje | `@dimaxxing` | `@skitlessq` | **`@Daiazal`** |
| :--- | :--- | :--- | :--- |
| **Protagonista visual** | Skin 3D ajolote in-game | Rig 3D + ojos 2D planos (sin boca) | **Silueta 2D contorno blanco (sentado + rotoscopia) + 3D en intros nuevas** |
| **Duración dulce** | 20–66 min (med. 673K en 66m+) | 11–17 s | **40–77 min (med. 2.07M en 55m+)** + **Shorts de 9–16 s** |
| **Ritmo intro (`1m`)** | Muy rápido (`1.9–2.9 s/plano`) | Rápido (`1.7–3.3 s/plano`) | **Moderado y respirado (`2.5–4.5 s/plano`, sin estilo MrBeast)** |
| **Miniatura ganadora** | Ilustración pintada (293K) | — | **Cielo claro + texto pixel blanco + flecha roja + mob raro (2.21M!)** |
| **Humor central** | Comentario continuo a ~195 wpm | Audio meme icónico + corte seco | **Ironía seca + lectura literal + drama de dev + contraste música alegre** |

### Acciones concretas y mínimas para nuestro sistema
1. **Reciclar el cold open (20–30 s) como Short/Reel:** diseñar el arranque animado de cada episodio largo para que funcione como pieza autónoma vertical (`9:16` con título pixel superior y CTA mínimo), duplicando ROI de animación.
2. **Probar la miniatura de "alta claridad diurna" en A/B (`video-variants`):** 1–3 palabras en fuente pixel blanca con contorno negro grueso + 1 flecha roja curva + entidad rara sobre fondo limpio de Minecraft, frente a nuestra miniatura 3D atmosférica.
3. **Regla anti-sobre-edición en ensayos/reviews:** mantener planos medios de `2.5–4.5 s`, dejar silencios reales en gameplay de terror/exploración y **apagar la cama musical** cuando el sonido del juego hace el trabajo.
4. **Música de contraste irónico (solo libre/licenciada):** usar pistas alegres/retro-indie bajo historias oscuras o absurdas de mods; guardar drones oscuros solo para la anticipación inmediata al susto.
5. **Bumper de capítulo breve y claro:** voz/TTS anunciando categoría + tarjeta de título de 1.5 s (y/o **triple split vertical** en el hook para previsualizar 3 mods a la vez).
6. **Filtro anti-AI-slop al elegir mods (`5RgnJXfeRM0`):** antes de grabar mods comunitarios (especialmente de *The Sift*), revisar texturas, sonidos y reseñas para evitar mods *vibecoded*; si aparece uno, llamarlo abiertamente.
7. **Micro-gags de comunidad:** un rasgo visual o gesto recurrente en nuestro avatar/personaje + un pequeño detalle nostálgico (*revisar mods con cofres*, GUI falsa *MS-Paint* para chistes puntuales, `"dumb idiot"` en garabato).

---

## 9. Forense de edición, cámara (sin gameplay), motion graphics y curvas Bézier

> **Método (2026-12-29):** Extracción de **14 tiras densas** (`4–8 fps` en intros/MG/texto + barridos del cuerpo `0.4 fps` en `QdRM4xruiiM` y `Rnaz8BveiE0`, guardadas en `references/daiazal/motion/`) + **tracking cuadro a cuadro a `30 fps`** (`numpy` + `PIL`, diferencia contra fondo limpio y máscaras de color aisladas) con ajuste `cubic-bezier(x1, y1, x2, y2)` en pure NumPy.

### A. Cómo se mueve la cámara (quitando gameplay)

| Contexto | Tipo de movimiento | Evidencia observada |
| :--- | :--- | :--- |
| **Host sentado en bloque** (cuerpo del video) | **Trípode estático (`0 %` zoom, `0 px` drift)** | `BlyXq9UzPc8 37–40s`, `QdRM4xruiiM 67–70s / 95–107s`: la cámara no tiembla ni hace Ken Burns; la vida viene del entorno vanilla (gato pasando, partículas) y de los **cambios de pose en *stepped hold* del avatar (`~2–4 fps`)**. |
| **Tarjetas de capítulo sobre fondo borroso** | **Entrada con *push-in* + deriva mínima (`+2–4 %` total)** | `Rnaz8BveiE0 30.8s`: `+2.1 %` en `1.0 s`. `BlyXq9UzPc8 22.7s`: entrada `+12 %` en `13 f` y deriva `+2.7 %` en `1.53 s`. `QdRM4xruiiM 58.5s`: `+4.0 %` hasta `f14`, luego *settle* suave de vuelta a `+1.5 %`. |
| **Lectura literal de páginas / CurseForge** | **Hold estático → *whip-jump* en `1–2` cuadros** | `Rnaz8BveiE0 73.0–75.5s` (medido por correlación de fase): `[0, 0, -61, -61, 0×5, -129, -129, 0×18, -208, 0×4, -97] px/frame` @ 360p (equiv. `~180–620 px/frame` @ 1080p). **No** hace paneo lento continuo: **clava** en la palabra leída `0.17–0.60 s` y salta de golpe a la siguiente. |
| **Capturas web estilo ensayo (`2023–2024`)** | **Tarjeta 3D flotante inclinada + scroll suave** | `lq2ikUN77EE 7.8–11.2s`: página de CurseForge con rotación en perspectiva (`Y/Z`) acercándose suavemente mientras desplaza hacia abajo. |
| **Smash-zoom cómico en skits** | **Zoom agresivo + *motion blur* direccional / *ghosting*** | `Rnaz8BveiE0 7.75–9.25s`: acerca a `"SUPER SCARY!!"` con desenfoque doble `2–4 frames` y corta seco (*hard cut*) a `"0 DOWNLOADS"` con micro-shake horizontal. |
| **Intros 3D (`GAMGAM5000_`)** | **Planos arquitectónicos fijos + cortes secos** | `QdRM4xruiiM 12–21s`: cenital ajedrezado → perfil bajo lateral → plano héroe → contrapicado inclinado mostrando el cubo morado hacia cámara. Sin órbita gratuita. |

### B. Objetos editados: texto, imágenes y *motion graphics*

1. **Tipografía (4 registros bien separados):**
   - **Títulos de capítulo (`PORTAL GUN`, `LAND CRAFT`, `MIRROR HORROR PROJECT`):** display redondeada/cómic en mayúsculas, **inclinada `-12° a -14°`**, relleno degradado vibrante (naranja→morado o rojo oscuro), **borde negro grueso + sombra dura/3D**, sobre gameplay con **Gaussian blur** fuerte.
   - **Números y *bumpers* (`10,000`, `ZERO`, `10 THOUSAND DOWNLOADS`, `LEVEL 0`):** fuente pixel/Minecraft blanca pura, **contorno negro sólido, cero caja**. En `bumpers` (`70.0s`) añade una **copia gigante translúcida de eco** detrás sobre fondo espiral/túnel.
   - **Texto cinético de ensayo (`fx_zXYoQkx8`, `lq2ikUN77EE`):** palabra por palabra sincronizada a la voz en **2 estilos**: (a) brush/cómic morado con borde negro (`SLOWLY / BUT / DRASTICALLY`) sobre fondo borroso; (b) sans fina metálica (`LOSE SIGHT`) + sans ultra-bold blanca gigante (`UNIQUE`) con **eco translúcido** sobre shader nítido.
   - **Anti-humor minimalista:** tarjeta negra `1.0 s` (`21.6–22.6s`, `BlyXq9UzPc8`) con serif blanca diminuta centrada (`subscribe teehee`), corte seco de entrada y salida.
2. **Imágenes y pruebas integradas:**
   - **Tarjetas de comentarios / CurseForge / Reddit:** oscuras o claras tal cual captura real, **entrando al lado de la mano extendida del host** (`BlyXq9UzPc8 38.6s`, con **Wave Warp / onda horizontal** de ~`0.35 s` hasta quedar plana) o a pantalla completa **con la silueta pisando por delante** (`QdRM4xruiiM 90–112s`, `5RgnJXfeRM0 20s`).
   - **Ítems PNG de Minecraft (`zPkLJNahZ7w 30.5–31.3s`):** aparecen secuencialmente de izquierda a derecha junto a la mano del avatar; al cambiar de concepto (`overworld` → `Nether`) **se reemplazan en corte seco** (`31.33s`).
   - **Garabatos / manos en perspectiva:** flecha + `"dumb idiot"` en trazo blanco (`zPkLJNahZ7w 28.5s`), mano gigante apuntando a cámara o pulgar arriba (`QdRM4xruiiM 65s, 85s`), meme *ghosteado* a `~30 %` opacidad sobre gameplay (`Rnaz8BveiE0 107.5s`).
   - **Rúbricas y splits:** fondo morado con trama *halftone* (`MlaZE6f_lw0 50–56s`) y **triple split vertical con esquinas redondeadas** (`BlyXq9UzPc8 10.4–14.2s`, `QdRM4xruiiM 24s`) mostrando 3 mods simultáneos.

### C. Velocidad y distribución de curvas Bézier medidas (`30 fps`)

| Animación medida | Video / Timestamp | Duración | Escala / Recorrido | Overshoot | Curva `cubic-bezier` ajustada | `RMSE` | Carácter |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Pop-in de cifra pixel (`10,000`)** | `Rnaz8BveiE0 44.8s` | **`4 f` (`133 ms`)** | `0 → 211 px` (ancho) | **`+3.3 %`** | **`(0.55, 0.50, 0.25, 1.15)`** | `0.0098` | Snap elástico casi instantáneo |
| **Entrada tarjeta comentario (Wave Warp)** | `BlyXq9UzPc8 38.6s` | **`9–12 f` (`300–400 ms`)** | `91%` en `f1` → `100%` | `0 %` | **`(0.00, 1.20, 0.15, 0.90)`** | `0.0271` | *Front-loaded expo-out* muy agresivo |
| **Pop-in de ítem PNG (Oak Log)** | `zPkLJNahZ7w 30.4s` | **`12 f` (`400 ms`)** | `0 → 95 px` (pico `107 px`) | **`+12.6 %`** | **`(0.00, 1.20, 0.15, 1.15)`** | `0.0672` | Rebote corto (*back-out* suave) |
| **Palabra gigante ensayo (`UNIQUE`)** | `fx_zXYoQkx8 42.0s` | **`6 f` (`200 ms`) al pico** | `43 → 135 → 110 px` (reposo) | **`+22.7 %`** *(vs reposo)* | **`(0.12, 1.20, 0.15, 0.90)`** | `0.1103` | Golpe rápido + *settle* seco + eco |
| **Push-in tarjeta `PORTAL GUN`** | `BlyXq9UzPc8 22.7s` | **`13 f` (`434 ms`)** + *hold* | `1.00 → 1.12×` (+2.7% deriva) | `0 %` | **`(0.00, 1.20, 0.25, 0.85)`** | `0.0381` | Rápido al inicio, freno largo |
| **Respiración tarjeta `LAND CRAFT`** | `QdRM4xruiiM 58.5s` | **`14 f` subida + settle (`1.77 s`)** | `323 → 336 → 328 px` (`+4.0% → +1.5%`) | Sí *(vuelve atrás)* | `expo-out` al entrar + regreso lento | — | Micro-zoom de impacto y calma |
| **Wipe vertical *halftone* morado** | `MlaZE6f_lw0 50.0s` | **`24 f` (`800 ms`)** | `4 → 356 px` (pantalla completa) | `0 %` | **`(0.16, 0.15, 1.00, 1.08)`** *(casi **lineal**)* | **`0.0060`** | Barrido constante y legible |
| **Deriva título `ZERO DOWNLOADS`** | `Rnaz8BveiE0 30.8s` | `1.0 s` (`30 f`) | `515 → 526 px` (`+2.1 %/s`) | `0 %` | **`linear`** `(0, 0, 1, 1)` | — | Ken Burns muy sutil |

### D. *Blur-to-sharp* en pop-ins (verificado cuadro a cuadro en `15_popin_blur_check.jpg` y `16_popin_blur_more.jpg`)

Los pop-ins de **elementos sueltos** (cifras, tarjetas, ítems PNG) **no** entran nítidos de golpe: arrancan con **Gaussian Blur + opacidad parcial** y el desenfoque **llega a `0 px` antes de que termine el *settle* de escala**:

| Pop-in | Evidencia (`30 fps`) | Nitidez relativa (vs reposo) | Qué ocurre |
| :--- | :--- | :--- | :--- |
| **`ZERO` (swap tras `10,000`)** | `Rnaz8BveiE0 47.05s` | — *(visual en strip `16`)* | `f4`: `10,000` se encoge con fade; `f5`: `ZERO` entra con **blur fuerte + ~55% opacidad**; `f6`: blur medio (~90% op.); **`f7` (`100 ms`): `0 px` blur (nítido)** |
| **`EXPLOSION COOLNESS`** | `MlaZE6f_lw0 49.95s` | — *(visual en strip `16`)* | `f4`: entra blureado y semitransparente; `f5`: casi nítido; **`f6` (`67 ms`): `0 px` blur** |
| **Tarjeta comentario (Wave Warp)** | `BlyXq9UzPc8 38.6s` | `45.6% → 51.4% → 61.8% → 71.7% → 100%` | Desenfoque + opacidad parcial + Wave Warp en `f5`, limpiándose progresivamente antes del reposo final |
| **Oak Log PNG** | `zPkLJNahZ7w 30.4s` | `76.3% → 92.7% → 108.6%` (`f3→f5`) | Blur se limpia en **`2 f` (`67 ms`)**, **mientras la escala/rebote sigue asentándose hasta `f12`** |
| **Contraejemplo — Tarjetas de capítulo** | `LAND CRAFT`, `PORTAL GUN`, `TRYING MODS` | `90–104%` desde `f1` | Los *hard-cut* de título a pantalla completa **no** llevan blur: golpean nítidos desde el primer cuadro |

> **Por qué se siente tan fluido:** elimina el aspecto de "sticker teletransportado". El ojo percibe inercia/enfoque físico y lee la palabra nítida justo antes del *settle* del `cubic-bezier`.

### E. Receta rápida para replicar el "feeling Daiazal" en `EffectCraft` / `HyperFrames`
1. **Entradas de UI, texto e ítems (combo pop-in completo):**
   - **Escala:** **`4–12 frames` (`133–400 ms`)**, `cubic-bezier(0.00, 1.20, 0.15, 0.90)` o `cubic-bezier(0.16, 1.00, 0.30, 1.00)` (*expo-out*), con **`+3–13 %` de overshoot** solo en pops cómicos/ítems.
   - **Gaussian Blur:** **`10 → 0 px`** *(ref. 1080p; `~3–5 px` @ 360p)* en los primeros **`2–4 frames` (`67–133 ms`, ~30–50 % de la entrada)** — **debe llegar a `0` antes de que termine la escala**.
   - **Opacidad:** **`45–60 % → 100 %`** en esos mismos `2–4 frames`. *(Si es swap rápido tipo `10,000 → ZERO`, añadir `1 f` de salida encogiendo + fade).*
   - *(Excepción: tarjetas de capítulo a pantalla completa entran nítidas desde `f0`, sin blur).*
2. **Wipes de sección y derivas de fondo:** **lineales** (`+2–3 %/s` en tarjetas fijas; **`24 f / 800 ms`** en wipes de trama/halftone).
3. **Lectura de capturas de texto:** no animar scroll largo si vas a leer frases cortas — **cortar/saltar en `1–2 frames`** hacia la frase hablada y dejarla quieta `0.2–0.6 s`.
4. **Cámara en planos de host:** **fija al 100 %**; la cadencia vive en el cambio de pose *stepped* (`2–4 fps`) del personaje, no en mover la cámara.

