# Análisis de estilo: @dimaxxing y @dimaxxed

> **Método (2026-12-19):** `yt-dlp` + `ffmpeg` en local, sin reproductor.
> - **Canal completo (66 videos):** metadatos (vistas, duración, fecha, capítulos), 66 miniaturas, 65 transcripciones automáticas (YouTube ASR) y 66 descripciones (créditos de música y miniatura).
> - **Muestra profunda (10 + 3 videos, 360p):** detección de cortes (`scene > 0.18`, calibrada contra frames reales; error estimado ±20 %), loudness EBU R128, nivel de la música bajo la voz (RMS en los huecos entre palabras), contact sheets de intro (1 fps), del video completo (48 frames) y tramos a 2 fps.
> - Muestra: `9XiwEC32Pmg` Wither Storm (1.72M) · `ZFTjTCz6B2Y` PC Explodes (1.67M) · `IX1mKSP7Yls` AAA Game (1.50M) · `0CoYaXDt9Y8` Cataclysm (1.01M) · `toH7KbNZwZs` LEGO (878K) · `nhNtS8Go0Mw` Horror Peak (714K) · `74LvW2-BhkQ` ChatGPT mobs (652K) · `rCWCRWJFCBk` Java Wither (274K) · `Z8NVjgA0KLA` Civilización 250 jugadores (164K) · `wfy1wDbqPaM` Anvils (20K, el peor). Segundo canal: `G5r62LXCWPU` `HCy7gg9V6ZY` `T6guRCrIKtU`.
> **Límites:** Claude no escucha el audio. Música y SFX salen de mediciones, créditos y transcripción; lo marcado **(inferido)** no se comprobó de oído. La pasada de escucha queda pendiente para Antigravity (sección 9).

## 1. El canal en cifras

| | @dimaxxing | @dimaxxed |
| :--- | :--- | :--- |
| Suscriptores | 174K | 17.1K |
| Videos | 66 largos, **0 Shorts** | 3 (nov 2025 – feb 2026) |
| Rol | Comentario con personalidad sobre mods, retos y eventos | Utilidad: lista de mods, modpack propio *Visualsmaxxing*, showcase técnico |

**Etapas:**

| Periodo | Formato | Resultado |
| :--- | :--- | :--- |
| 2023 – mediados 2024 | Retos de advancements ("Blazing Caves"), "Minecraft but…" | 20–100K |
| Jul 2024 | Primer *mod rabbit hole* (Alex's Caves, 84 min) | 897K: cambio de rumbo |
| Dic 2024 – Feb 2025 | Trío visual: AAA, LEGO, ChatGPT y luego PC Explodes | 650K–1.67M (sus picos) |
| Ago – Dic 2025 | **Un video por semana, casi siempre sábado**, review/challenge de un mod. Capítulos en todos | 250–750K estable |
| 2026 | Pausa dic–abr, semanal abr–jun, pausa hasta nov. Evento de civilización (128 min) | Wither Storm 1.72M, el resto 95–713K |

**Qué rinde (66 videos, mediana de vistas):**

| Variable | Mediana |
| :--- | :--- |
| Duración < 10 min (n=6) | 25K |
| 10–20 min (n=21) | 157K |
| 20–40 min (n=21) | 359K |
| 40–66 min (n=11) | 321K |
| **66–150 min (n=7)** | **673K** |
| Título "Minecraft but…" (n=6) | 85K |
| Título con "Mod" (n=12) | 254K |
| Título en pregunta (n=9) | 274K |

**Lectura:** su nicho es "**este mod convierte Minecraft en otro juego**" (Dark Souls, Terraria, MMORPG, AAA). Los retos genéricos "Minecraft but…" son su formato más débil. Los videos largos con capítulos rinden más.

**Prueba de títulos en vivo:** `ngJmc2ucQtg` cambió de título el mismo día de subida (de una frase en minúsculas con tono de meme a "A Minecraft Horror Mod So Bad It's Good"). Usa A/B de títulos.

## 2. Miniaturas

### 2.1 Estilo y rendimiento

| Tipo | n | Mediana | Notas |
| :--- | :--- | :--- | :--- |
| **Ilustración pintada por encargo** | 48 | **293K** | Estándar desde jul 2024. Acreditada en la descripción: unos 15 ilustradores freelance que rotan (el más repetido, 6 veces) |
| Render in-game con shaders | 8 | 104K (media 539K) | Bimodal: incluye 3 de sus 4 mayores éxitos (AAA, PC Explodes, LEGO) cuando **el look ES la premisa** |
| Captura simple o UI | 10 | **37K** | Todos sus fracasos: Anvils 20K, Random Drops 24K, Dementia 15K |

### 2.2 Reglas observadas en las ilustraciones

1. **Mascota fija:** su skin (ajolote rosa/magenta) aparece en casi todas. Es la marca del canal, no su cara.
2. **Contraste de escala:** jefe o criatura enorme frente a un héroe rosa pequeño (Wither Storm, Eldritch Ocean, Orespawn).
3. **Paleta complementaria saturada:** magenta contra cian/teal, rojo contra negro, amarillo contra violeta. El rosa de la mascota siempre contrasta con el fondo.
4. **Acción en diagonal** con líneas de velocidad, rayos y partículas. No hay poses estáticas.
5. **Texto en 13 de 66** (mediana 239K, frente a 250K sin texto): 1–3 palabras en **fuente pixel de Minecraft, minúsculas y tono seco** ("mother.", "omnipotent", "800+ FOODS", "NO HIT"). El texto añade un chiste o una cifra, nunca repite el título.
6. **UI de Minecraft como soporte del texto** en los retos: toast de advancement ("Overwarden", "Endergeddon"), burbujas de chat (ChatGPT).

Referencias: [dimaxxing/thumbs/](dimaxxing/thumbs/) (5 mosaicos por fecha + 13 sueltas con vistas en el nombre).

## 3. Hooks

### 3.1 Fórmula actual (jun 2025 – hoy)

| Tramo | Función | Mecánica observada |
| :--- | :--- | :--- |
| **0–5 s** | Afirmación + el mejor plano del video | "Esto es X" / "Imagina un mob que…" / una definición ("el horror es… el terror es…"). El plano sale del clímax (cold open) |
| **5–20 s** | Alcance en tríada con remate | Lista de 3 cosas que suben de escala y cierran con un chiste que la rompe (p. ej. tras los monstruos colosales, "y también pistolas de pedos") |
| **20–35 s** | Motivo para quedarse | Promesa explícita (mirar hasta el final para entender el secreto), mecánica interactiva (cartón de **bingo** de clichés de horror que se tacha durante el video, comenten con timestamp si se asustaron) o conflicto con la comunidad (comentarios de "Bedrock es más difícil" en pantalla) |
| **30–45 s** | **Transición de firma** | "Pero antes de adelantarnos…" → *"it all started with a tree, then an upgrade"* → montaje rápido de preparación. Aparece en **29 de 65** transcripciones y en casi todos los videos desde jun 2025 |

### 3.2 Variantes que funcionan

- **Anáfora visual** ("esto soy yo haciendo X. Esto soy yo haciendo Y. Esto es publicidad engañosa"): tres planos de payoff seguidos y un giro.
- **Marco narrativo** (Civilización): el avatar junto a una fogata cuenta la historia y vuelve a cuadro entre segmentos (0, 18, 32, 47 y 59 s).
- **Premisa en una frase + demo inmediata** (2024): "¿Puedo pasarme Minecraft antes de que explote mi PC?" y a los 5 s ya está jugando.

### 3.3 Lo que no hace

No dice "hola, soy…". Pide suscripción en 41 de 65 videos, pero solo 3 lo hacen en los primeros 30 s, y en tono de chiste. No pone intro con logo, salvo la intro 3D de @dimaxxed.

## 4. Comedia

Ritmo: **178–211 palabras/min** constantes en todos los videos medidos (2024–2026), con muy pocas pausas de más de 1.5 s (5 en 12 min en ChatGPT). La densidad de chistes no se midió: por lectura de transcripciones, hay un remate o reacción casi en cada bloque de 5 s **(inferido)**. El humor es la columna del canal: el mod es la excusa.

| # | Mecánica | Ejemplo (parafraseado) |
| :--- | :--- | :--- |
| 1 | **Elogio y retractación** | "Se ve mejor que la vida real… mentira, se ve fatal sin shaders" |
| 2 | **Personificar al jefe o mob** | Bautiza al Wither Storm con nombre humano, lo llama su mejor amigo y se despide de él antes de matarlo |
| 3 | **Falsa precisión técnica** | Al lanzar algo "calcula" ángulo, momento y resistencia del aire, y falla por mucho |
| 4 | **Leer el texto del juego y contestarle** | El juego anuncia algo épico y él responde "sí, claro, gracias" |
| 5 | **Auto-corrección** | "Activamos la segunda fase. Perdón, era la sexta" |
| 6 | **Juego de palabras explicado** | Convierte el nombre del mod en verbo, o "boils down" + desierto caliente, y luego explica el chiste |
| 7 | **Meta-producción** | Editó hasta las 5 a. m., la PC a 72 °C, la miniatura le costó caro, OBS congelado |
| 8 | **Referencias de internet del momento** | Apuesta en Polymarket sobre sí mismo, Fortnite, "Valve no sabe contar hasta 3", looksmaxxing |
| 9 | **Guerra de ediciones** | Java contra Bedrock como motor de un video entero (Java Wither) |
| 10 | **Pánico repetido en acción** | Repite órdenes de esquivar en bucle mientras le pegan |
| 11 | **Escalada absurda en listas** | Rimas encadenadas o un jefe descrito como "acróbata, gimnasta, bailarín de ballet" |
| 12 | **Lenguaje PG-13** | Groserías suaves y "what the…" cortado: aparece en 63 de 65 videos. Corta antes de la palabrota |

**Tono:** sarcasmo seco y autoparódico, nunca cruel con el espectador. La persona en tercera persona ("de-Maxing") y los apodos ("Chump Maxing") construyen personaje.

### 4.1 Comedia visual: cómo se edita un chiste

> **Método:** 36 remates (6 por video en ChatGPT, LEGO, AAA, Java Wither, Wither Storm y PC Explodes, repartidos a lo largo de cada video) más 4 gags conocidos. Tiras de 6 s a 4 fps alrededor de cada remate. Además se midió el tiempo entre 718 palabras de remate y el corte siguiente en los 10 videos de la muestra.

**Hallazgo principal: la mayoría de los chistes no tienen tratamiento visual.** En 24 de los 36 remates la imagen es POV de gameplay sin zoom, texto ni efecto (23 de 30 si se excluye ChatGPT, donde el chat en pantalla es el formato). El chiste vive en la voz y en el corte normal. El tratamiento visual se reserva para 1 de cada 3 o 4 remates, y por eso pega.

**El corte no se sincroniza con el remate.** Mediana del remate al corte siguiente:

| Palabra de remate | n | Mediana | Corte en < 1 s |
| :--- | :--- | :--- | :--- |
| "get it" (explica el juego de palabras) | 15 | 2.4 s | 20 % |
| "anyways" (cambia de tema) | 27 | 2.8 s | 22 % |
| "what the" | 101 | 3.2 s | 20 % |
| "kidding" (retracta) | 27 | 3.6 s | 19 % |
| "never mind" | 19 | 5.0 s | 26 % |
| "okay" (reinicia tras el chiste) | 529 | 4.3 s | 16 % |
| *Momento al azar (control)* | 3000 | 2.9 s | 23 % |

El ritmo de corte es constante y el chiste viaja encima. Las retractaciones ("kidding", "never mind") **sostienen el plano** 1–2 s más que el azar para que la imagen desmienta la frase. Los cambios de tema ("anyways", "get it") cortan un poco antes. Ojo: el timing del ASR tiene ±0.5 s de error y n es chico.

**Las 10 técnicas visuales que sí usa:**

| # | Técnica | Ejemplo | Cómo se arma |
| :--- | :--- | :--- | :--- |
| V1 | **Escalera de zoom al presentador** | Cataclysm 0:03–0:09 | Avatar en tercera persona quieto como "presentador". Plano general → medio (0:06.75) → primer plano de la cara (0:08.5). Cada escalón cae en una frase del chiste; el último, en el remate |
| V2 | **Mostrar la prueba (el recibo)** | AAA 0:16–0:21 (lista con 6 versiones del mismo pack) · Wither Storm 0:12–0:14 (el portal mal construido por el pánico) | La voz dice algo vergonzoso y el corte muestra la evidencia en pantalla: UI ampliada o el objeto en POV |
| V3 | **Corte a la revelación** | LEGO 3:18.5 (aldeano LEGO en primer plano) · LEGO 4:21.5 (zombi) | El sujeto ridículo entra por corte seco en primer plano, centrado. El comentario llega después: la imagen es el remate |
| V4 | **Corte de contraste: caos → calma** | Wither Storm 0:09.75 → 0:10 | Del Nether lleno de enemigos a un plano general tranquilo del avatar en una cima nevada, mientras la voz dice "paz y tranquilidad" |
| V5 | **Tarjeta negra solemne → chiste** | Wither Storm 1:08–1:11 | Corte a negro con solo el texto del juego en verde ("nada construido dura para siempre…"). Luego corte seco al jefe y a la broma de que es su mejor amigo |
| V6 | **Two-shot con el monstruo** | Wither Storm 1:13–1:16 | Avatar posado al lado del jefe gigante, como foto de amigos. Es la misma composición de contraste de escala que las miniaturas |
| V7 | **Push-in a la burbuja de texto** | ChatGPT 1:09–1:10, 3:10 | La cámara se acerca girando a la burbuja del mob para leer la respuesta. Antes: corte a pantalla completa del chat mientras teclea (la preparación se lee en tiempo real) |
| V8 | **Letterbox + zoom** | ChatGPT 4:11 (al chat) · PC Explodes 14:30 (barras de cine sobre un plano de asombro) | Barras negras para dar "dramatismo" a algo trivial |
| V9 | **Corte a lo mundano tras el susto** | Wither Storm 7:05 (al inventario) · PC Explodes 14:32 | Después del clímax, corte seco al inventario o a una tarea aburrida: desinfla la tensión |
| V10 | **Punch-in al HUD como remate** | Java Wither 0:13 (hotbar), 0:16 (corazones) · Java Wither 10:49.9 (cara de zombi) | Acercamiento seco al dato o a la cara del mob que "responde" al chiste |

**Lo que no usa** (no apareció en los 40 tramos): memes insertados de fuera del juego, emojis, stickers, texto de subtítulo animado, efectos de sonido visuales tipo cómic ni congelados con texto. Los 2 inserts externos son capturas de comentarios de YouTube (Java Wither) y la hoja de cálculo del evento (Civilización), y funcionan como prueba, no como meme. La detección automática de congelados (`freezedetect`) dio cientos de positivos falsos por menús y planos quietos; no se usa como dato.

**Reglas para nuestra edición:**

1. Tratamiento visual en 1 de cada 3–4 chistes, no en todos.
2. Preferir **evidencia dentro del juego** (UI, objeto, mob en primer plano) a gráficos añadidos.
3. Escalera de zoom de 2–3 escalones sobre el avatar para el chiste del hook.
4. Para una retractación, **sostener el plano** 1–2 s y dejar que la imagen contradiga la frase.
5. La composición de las miniaturas (avatar pequeño junto a algo enorme) también se usa dentro del video como gag (V6).

Frames: `dimaxxing/frames/dx-humor_*` (11) y `dx-pcexplodes_14m30s_letterbox-asombro.jpg`.

## 5. Pacing (medido)

| Video | Vistas | Dur. | Plano medio | Mediana | 1er min | Pal./min |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Wither Storm | 1.72M | 43 min | 4.4 s | 2.8 s | 2.2 s | 196 |
| PC Explodes | 1.67M | 22 min | 4.0 s | 2.3 s | 2.7 s | 188 |
| AAA Game | 1.50M | 15 min | 3.4 s | 2.0 s | 2.3 s | 199 |
| Cataclysm | 1.01M | 66 min | 4.6 s | 2.0 s | 1.9 s | 182 |
| LEGO | 878K | 14 min | 3.7 s | 2.2 s | 4.3 s | 190 |
| Horror Peak | 714K | 36 min | **6.4 s** | 3.9 s | 2.9 s | 200 |
| ChatGPT mobs | 652K | 12 min | 3.7 s | 2.8 s | 2.9 s | 210 |
| Java Wither | 274K | 15 min | 5.7 s | 3.7 s | 2.5 s | 195 |
| Civilización | 164K | 128 min | 4.6 s | 2.7 s | 2.1 s | 178 |
| Anvils (fracaso) | 20K | 18 min | 3.3 s | 2.3 s | 2.9 s | 190 |
| *@dimaxxed* lista de mods | 498K | 8 min | **2.5 s** | 1.6 s | 1.8 s | 178 |
| *@dimaxxed* Toxic Caves | 146K | 22 min | 3.1 s | 2.4 s | 3.0 s | 185 |

**Reglas:**

1. **La voz es el metrónomo.** Menos del 1 % del tiempo queda sin habla (9 de 10 videos; 4 % en Civilización). El metraje se corta para eliminar el tiempo muerto: *jump cuts* cada 2–3 s en la preparación.
2. **El hook es más rápido que el cuerpo** (1.9–2.9 s por plano el primer minuto, frente a 3.4–6.4 s de media).
3. **Densidad que respira:** los cortes por minuto oscilan entre 2–4 (exploración y momentos de asombro) y 22–28 (montajes, combate). El horror alarga el plano (6.4 s) para crear tensión.
4. **Estructura cronológica comprimida:** hook → "tree, then an upgrade" → montaje de preparación → set pieces (jefe o bioma) → clímax → cierre.
5. **Cierre abrupto:** menos de 20 s. Un chiste o CTA corto ("suscríbete por mis niveles de cortisol") y la tarjeta final hacia otro video. Sin resumen. A veces corta a media reacción.
6. **Capítulos** en todos los largos desde jul 2025 (hasta 68 en uno de 65 min).
7. **El montaje no explica el fracaso:** Anvils tiene el mismo ritmo que los hits (3.3 s y 190 pal./min). Lo que falló fue concepto, miniatura y música (sección 7).

## 6. Edición y efectos

### 6.1 Catálogo (con timestamps)

| # | Patrón | Dónde | Notas |
| :--- | :--- | :--- | :--- |
| 1 | **Cold open de sizzle con música** | Wither Storm 0–45 s · LEGO 10–22 s · Cataclysm 14–33 s | Los mejores planos del video sin orden, con música fuerte. Luego vuelve al presentador |
| 2 | **Punch-in digital a la cara del avatar** | PC 0:04 · Cataclysm 0:07–0:09 · Civilización 0:05 | Remata un chiste con un zoom seco sobre la skin en tercera persona |
| 3 | **Zoom a un elemento del HUD** | Java Wither 0:13 (hotbar), 0:16 (corazones) | El HUD real como prueba ("mira cuánto daño recibí") |
| 4 | **Smash-zoom a un objeto** | AAA 5:26 (portal) | Acercamiento en 0.5 s para el detalle de textura |
| 5 | **Letterbox + zoom en el chat** | ChatGPT 4:11 | Barras negras y acercamiento al cuadro de texto: beat cómico de "pausa dramática" |
| 6 | **Diálogo tecleado en pantalla** | ChatGPT 4:00–4:30 | La comedia se lee: se ve escribir y luego la respuesta del mob ampliada |
| 7 | **Comentarios de YouTube apilados** | Java Wither 0:22–0:26 | 4–5 capturas de comentarios que entran sobre la escena: el conflicto como motivo |
| 8 | **Toast del mod + trayectoria dibujada** | Java Wither 0:31–0:33 | Notificación tipo toast con el nombre del mod y una línea de trayectoria |
| 9 | **Cartón de bingo en GUI de Minecraft** | Horror 0:22–0:35, vuelve en 29:00 | Grilla 4×3 gris biselada con ✓ verdes. Un MG nativo que se reutiliza como marcador |
| 10 | **Texto de advertencia en fuente pixel roja** | Cataclysm 0:12 ("flashing lights warning"). En Wither Storm 20:40 el aviso de tinnitus es hablado | Cortesía y chiste a la vez |
| 11 | **GUI nativa como gráfico** | Todos: tooltips de inventario, crafteo, libros ("it has escaped", Horror 16:44), toasts | Casi nada de MG externo: la interfaz del juego hace de gráfico |
| 12 | **Subtítulos de sonido de Minecraft activados** | Horror (todo el video) | La lista de sonidos ("Footsteps", "Gravel crunches") en la esquina genera tensión |
| 13 | **Radial/zoom blur** en movimientos bruscos | Horror 0:11 | — |
| 14 | **Marco narrativo con fogata** + split-screen + hoja de cálculo del evento | Civilización 0:01, 0:12, 0:36 | Documentación del evento como prueba. Pantalla partida en duelos |
| 15 | **Tarjeta de título del evento** sobre negro | Civilización 0:51–0:53 | "welcome" → "welcome to" + logo |
| 16 | **Planos cinematográficos con shaders** para clímax y cierre | PC 19:25 · Civilización 2:05:48 | El shader se reserva para momentos de asombro |
| 17 | **Tarjeta de capítulo pixelada** (fondo del juego pixelado + ícono en slot + título pixel) y **wipe con forma pixel** | @dimaxxed mods 0:12, 0:23 · Toxic Caves 0:30 | ~1.5 s por tarjeta. Lo más cercano a una plantilla MG |
| 18 | **Intro 3D por encargo** (23 s, acreditada) | @dimaxxed Toxic Caves 0–23 s | Monocromo verde, explosión nuclear y flashes blancos |

### 6.2 El "look" sale de mods de cliente, no de postproducción

Su segundo canal publica la lista completa (`G5r62LXCWPU`, 498K vistas). Las piezas clave para nuestro pipeline de grabación:

- **Cámara y cuerpo:** Camera Overhaul (inclinación y balanceo), Fresh Animations, 3D Skin Layers, 3D Armor.
- **Partículas y clima:** Falling Leaves, Particle Rain, Particular, Subtle Effects, Visuality, Effectual, Explosive Enhancement, Shimmer, Better Clouds, Smooth Skies.
- **Interfaz:** Immersive Hotbar (la hotbar se oculta si no se usa), EMI, Jade, AppleSkin, Fancy Toasts, Status Effect Bars.
- **Sonido:** Sound Physics Remastered (reverberación y oclusión), AmbientSounds, Presence Footsteps, Drip Sounds, Cool Rain, Sounds, Gentler Weather Sounds.

**Lectura:** el 80 % de la "edición" que se percibe es gameplay con *juice* de mods más cortes rápidos. El montaje añade zooms, textos mínimos y música.

## 7. Sonido y música

### 7.1 Mediciones

| Video | LUFS integ. | LRA | True peak | Música bajo la voz | Huecos en silencio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Wither Storm | -16.7 | 5.4 | +0.2 | 10.3 dB | 9 % |
| PC Explodes | -21.8 | 6.3 | -1.7 | 17.4 dB | 42 % |
| AAA Game | -18.5 | 6.0 | +0.4 | 9.9 dB | 25 % |
| Cataclysm | -20.9 | 8.3 | -1.9 | 15.8 dB | 31 % |
| LEGO | -17.9 | 6.1 | +0.2 | 15.1 dB | 32 % |
| Horror Peak | -18.5 | 5.6 | -0.9 | 13.7 dB | 15 % |
| ChatGPT mobs | -18.5 | 5.1 | +0.1 | 9.0 dB | 20 % |
| Java Wither | -17.0 | 4.8 | -1.0 | 12.0 dB | 9 % |
| Civilización | -16.5 | 8.7 | **+4.6** | 11.2 dB | 19 % |
| **Anvils (fracaso)** | -16.8 | 7.5 | -1.6 | **24.6 dB** | **46 %** |
| *@dimaxxed* (3 videos) | -17 a -20 | 3.5–4.8 | ≈0 | 5–8 dB | 6–17 % |

*"Música bajo la voz" = diferencia entre la voz (percentil 75) y el piso en los huecos entre palabras. "Huecos en silencio" = huecos por debajo de -45 dBFS.*

**Reglas:**

1. **Cama musical casi permanente**, 9–17 dB bajo la voz. Se corta a silencio en momentos puntuales (tensión, asombro, remate): de ahí el 9–42 % de huecos sin música.
2. **El fracaso casi no tiene música** (24.6 dB bajo la voz, 46 % de huecos en silencio). n=1: correlación, no causa. Aun así coincide con la idea de que la cama sostiene la energía de un comentario continuo.
3. **El canal de showcase sube la música** (5–8 dB bajo la voz): tono de video musical.
4. **Masterización floja:** -16.5 a -21.8 LUFS (YouTube normaliza a -14 y no sube los videos quietos), picos en 0 dBFS y +4.6 en Civilización (clipping). **No copiar:** nuestro estándar sigue en `tools/qa-export.ps1`.

### 7.2 De dónde sale la música (53 de 66 descripciones con lista, 231 temas)

| Fuente | Peso | Ejemplos |
| :--- | :--- | :--- |
| **OST de indies y juegos de acción** | La mayor | Terraria (7), ULTRAKILL (6), Windblown (6), Enderscape (4), Outer Wilds (4), Crab Champions (4), Hades, Undertale, Deep Rock Galactic, Metal Gear Rising, Persona 5, DOORS |
| **Compositores de Minecraft** | Media | C418, Aaron Cherof, OST de mods (Alex's Caves) |
| **Clásica en clave irónica** | Baja | Ave Maria (Schubert) ×3, Morning Mood (Grieg) ×2 |
| **Memes musicales** | Baja | The Mariachis, Dead or Alive, The Caretaker, "type beats" |
| **Con licencia** | 27 descripciones | Fesliyan Studios (licencia comercial), Lickd |

**Regla de selección:** la música cita al juego que el mod imita (OST de Terraria para el crossover con Terraria, tema del Wither Storm de Story Mode y su versión metal para el Wither Storm, OST de Alex's Caves). La música es parte del chiste o de la tesis del video.

### 7.3 SFX

- La base es **audio del juego enriquecido por mods de sonido** (reverberación de Sound Physics, ambientes, pasos) **(inferido de la lista de mods)**.
- Avisos de tinnitus y luces intermitentes antes de los picos.
- **Pendiente de oído:** stingers, SFX de meme, si hay *ducking* y a qué velocidad, y si los cortes caen en el beat.

## 8. @dimaxxed (segundo canal)

| Video | Vistas | Qué es | Formato |
| :--- | :--- | :--- | :--- |
| How to Make Minecraft Feel Brand New Again | 498K | Revela los ~45 mods de su look y sonido | 8 min, 46 capítulos, una tarjeta pixelada por mod, plano medio de 2.5 s. Premisa en broma: "filtrar los mods de dimaxxing sin que se entere" |
| Very Important Update… | 56K | Lanza su modpack *Visualsmaxxing* | 6 min, monólogo con chistes sobre el nombre. Cierre "gracias por venir a mi TED Talk" |
| Alex's Caves Deep Dive – Toxic Caves | 146K | Showcase enciclopédico de un bioma | 22 min, intro 3D por encargo, tarjetas de capítulo, narración más didáctica |

**Rol:** canal de utilidad. Convierte el interés por "cómo se ve tan bien" en un modpack propio y en el Discord. La comedia baja y la información sube.

## 9. Diferencias con SpeedSilver (ver [speedsilver-sword4000-style.md](speedsilver-sword4000-style.md))

| | SpeedSilver / Sword4000 | dimaxxing |
| :--- | :--- | :--- |
| Motor | Evento con 100–1000 jugadores, narración | Personalidad y comedia sobre un mod |
| 3D | Tráiler en Blender de 8–15 s | Ninguno. Shaders in-game para clímax |
| Motion graphics | Librería de 6–8 plantillas (mapa, calendario, recetas) | Casi nulo: GUI nativa, zooms, comentarios en pantalla |
| Ritmo | Inserts de 1–7 s sobre POV | Jump cuts de 2–3 s y voz continua a ~195 pal./min |
| Miniatura | Render 3D | Ilustración pintada con mascota |

## 10. Acciones para el proyecto

1. **Hook (`script-hooks` / `mc-script-hooks`):** agregar la fórmula de 4 tramos de la sección 3.1. Crear **nuestra propia frase de transición** (no copiar "tree, then an upgrade") y repetirla en todos los episodios.
2. **Miniaturas (`video-variants`):** ilustración con mascota o skin fija, contraste de escala, paleta complementaria y 1–3 palabras en fuente pixel con tono seco. Prohibido entregar capturas sin intervenir. Agregar filas a `references/thumbnails/refs.csv` con los casos de la sección 2.
3. **Grabación (`mc-flashback-cinematic`, `mc-explainer`):** evaluar el stack de la sección 6.2 (Camera Overhaul, Fresh Animations, 3D Skin Layers, partículas y mods de sonido) como "kit de juice" antes de grabar.
4. **Montaje (`video-pacing-edit`):** plano mediano de 2–3 s en preparación, de 4–6 s en asombro o tensión. Primer minuto por debajo de 3 s. Comedia visual según la sección 4.1: tratamiento en 1 de cada 3–4 chistes (escalera de zoom, prueba en pantalla, corte a la revelación, two-shot con el monstruo) y el resto solo voz sobre el corte normal. Cierre de menos de 20 s.
5. **Música (`video-pacing-edit`):** cama continua 9–15 dB bajo la voz, corte a silencio en remates y tensión, y tema elegido por afinidad con el juego que se cita. **Solo música con licencia** (librerías tipo Fesliyan o Lickd): los OST comerciales arriesgan Content ID.
6. **MG nuevos para `mc-animation-patterns.md`:** `E7` Cartón de bingo en GUI (marcador que vuelve), `E8` Comentarios apilados, `E9` Letterbox + zoom en chat, `D8` Tarjeta de capítulo pixelada con ícono en slot.
7. **Formato:** priorizar episodios "este mod convierte Minecraft en X" de 20–60 min con capítulos, frente a retos "Minecraft but…".
8. **Pendiente en Antigravity (Gemini con audio):** escuchar Wither Storm 0–2 min y 20–22 min, y ChatGPT 4–5 min. Anotar SFX añadidos, stingers, ducking, cortes en el beat y cómo entra la música en el cold open.

Frames: [dimaxxing/frames/](dimaxxing/frames/) (44: `dx-` dimaxxing, `dxd-` dimaxxed, timestamp en el nombre). Son de terceros: solo referencia local, en `.gitignore`.
