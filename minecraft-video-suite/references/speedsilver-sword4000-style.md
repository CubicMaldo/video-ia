# Análisis de estilo: @SpeedSilver y @Sword4000

> **Método:** reproductor de YouTube en el Browser pane (360p). Saltos a timestamps y contact sheets de 12–20 frames (0.5–1.5 s en intros, 4–7 s en barridos). Sin audio.
> **Muestra (9 videos):**
> - SpeedSilver: `s1ZCQMiXBhw` Tournament REMATCH (2:12, 2023) · `KnlAF_djhdc` 1000 Players Containment Zone (2:30, hace 1 mes) · `eKKaWAHKvoU` 100 Days Shapeshifter (38 min, 2021) · `cc5ng3CCd5A` Crafts Are Random (16 min, 2021).
> - Sword4000: `TS1A7gCl6eQ` Ancient Purge (2:20, 2023) · `1IW-8X27IWk` 200 Players Purge (2:46, hace 1 mes) · `Vge-ohrqlW0` Zombie Outbreak (1:41, 2023).
> **Límites:** nada de audio, música ni SFX. Resolución de 0.5 s: lo que dura menos no se ve. Lo marcado **(inferido)** no se vio directamente.
>
> **Segunda pasada (2026-12-19), secciones 5–12:** mismo método que [dimaxxing-style.md](dimaxxing-style.md). `yt-dlp` + `ffmpeg` en local: metadatos y miniaturas de los 40 videos del canal, subtítulos automáticos con tiempo por palabra de 37 (2 no tienen y 1 no bajó), y 9 videos completos a 360p (≈ 17 h): `30IfzIJ29wI` End, `AOoFgFMpOAQ` Purge, `cc5ng3CCd5A` Crafts Random, `eKKaWAHKvoU` Shapeshifter, `fGQyDuErueE` Civilization, `KnlAF_djhdc` Containment, `n1EA7xkeeys` One Block, `s1ZCQMiXBhw` REMATCH, `vwGkXN4AtsY` GRAND FINALE. Cortes por detección de escena (umbral 0.18, rebote 0.5 s, error ±20 %), loudness con `ebur128`, cama musical por RMS en los huecos entre palabras, tiras de 6 s a 4 fps alrededor de 36 remates. El audio solo se midió: ningún tema musical se identificó por oído. Sword4000 no entra en esta pasada.

## 1. Evolución y formato

| | SpeedSilver | Sword4000 |
| :--- | :--- | :--- |
| Canal | 4.02M subs, 40 videos | 2.06M subs, 426 videos |
| 2021 | Retos de 15–40 min ("Minecraft, But…", "100 Days"): título tipográfico, GUI gris, tarjetas de habilidad | — |
| 2022–hoy | "100 Players Simulate…" 1:20–3:00 h, 20–45M vistas; ahora "1000 Players" | Mismo formato, 1:10–3:30 h, 3–9M; trilogías video → REMATCH → FINALE |
| Constante | El gameplay POV es la mayor parte del metraje. El montaje se concentra en el **arranque (0–30 s)** y en **inserts de 1–7 s** | Igual, con tráiler más largo y segmento de reglas ilustradas |

**Lectura:** el estilo se mantuvo (GUI gris de Minecraft + madera + tráiler 3D) y la producción 3D subió de 7 s (2023) a 10–15 s con shaders (hoy).

## 2. Montaje 3D

### 2.1 Tráilers de arranque medidos

| Video | Duración tráiler | Planos | Ritmo | Cierre |
| :--- | :--- | :--- | :--- | :--- |
| SpeedSilver REMATCH | 0–7.3 s | 4 escenarios: arco, faro, castillo, muros | 1.5–2.5 s | Contador `97 → 100` |
| SpeedSilver 1000 Players | 0–10.5 s | Túnel con luz, castillo con god rays, patio con grupo, monstruos | 1.5–3 s | Contador `828 → 1,000` (12–13.5 s) |
| Sword4000 Ancient Purge | 0–10 s | Plaza, combate, herrería, calle, Coliseo | 1–3 s | Mapa sobre mesa (11–14 s) |
| Sword4000 Zombie | 0–15 s | Calle con tiendas, ciudad costera, acantilado con zombis, helicóptero, vitrina | 1.5–3 s | Mapa que se desenrolla (16.5 s) |
| Sword4000 200 Purge | 0–15 s | Aldea con antorchas, interior con partículas azules, combate con destello rojo | 1.5–3 s | Mapa (15–21 s) y luego reglas |

### 2.2 Look

- **SpeedSilver 2023:** sol duro, cielo azul saturado, bloom suave, sin shader pack visible.
- **SpeedSilver hoy:** luz volumétrica en haces (túnel y castillo), polvo en suspensión, más contraste.
- **Sword4000:** shader pack con *golden hour*, rim light cálido, profundidad de campo y *tilt-shift* (el Zombie lo usa en la ciudad costera), partículas de color como magia azul o destellos rojos, helicóptero y humo.
- **Rack focus:** el plano de la vitrina (Zombie 13.5–15 s) tiene primer plano desenfocado con foco en el fondo.
- **Texturas:** vanilla barebones en todos. La identidad viene de la luz y la cámara, no de un resource pack.

### 2.3 Rig y animación

- Modelo de jugador estándar con skins temáticas (romano, espartano, zombi, Santa hat). Extremidades rígidas que giran desde hombro, cadera, codo y rodilla, sin deformación orgánica.
- Los **props siguen la parte del cuerpo**: espada en la mano, cofre en el suelo, arma que gira con el brazo.
- Poses clave **mantenidas** al final del plano (saludo con brazo extendido en SpeedSilver, pose de ataque en Sword4000). Ciclo de caminata corto para entrar a cuadro.
- Secuencia típica de plano (inferida de los frames): entra al cuadro → acción de 1 s → pose congelada → corte.
- Cámaras casi fijas con deriva lenta. No hay movimientos de grúa complejos.

### 2.4 Receta para `mc-blender-cinematic`

1. **Intro de 8–15 s con 5–6 planos**, de 1.5–3 s, un escenario por plano.
2. Cada plano: una acción y una pose final mantenida 0.3–0.5 s.
3. Rigs FK por articulación, sin weight-paint orgánico. Easing visible.
4. Luz: sol duro y cielo saturado (look 2023) o *golden hour* con rim y volumétrico (look actual). DoF solo en 1–2 planos.
5. Plano final = **establishing** de la ubicación, luego **mapa o contador**.
6. Efectos de partículas por tema: magia azul (Purge fantasía), humo y fuego (Zombie), destello rojo (combate).

## 3. Motion graphics

### 3.1 Catálogo observado (con timestamps)

| # | Patrón | Dónde | Duración | Notas |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Contador de jugadores** (`97 → 100`, `828 → 1,000`, `48`) | SR REMATCH 7.5 s · SR 1000 12 s · SW Zombie 27 s | 1–2 s | Fuente blanca con sombra sobre escena 3D o gameplay. Aparece al cierre del tráiler y cuando cae la población |
| 2 | **Mapa del mundo sobre madera**, con o sin pines | SW Ancient 11–14 s · SW 200 Purge 15–21 s, 37 s, 72 s · SW Zombie 16.5–18 s (se desenrolla) · SR 1000 15 s, 144 s | 3–6 s | Siempre fondo madera. Plano cenital. Se reutiliza para actualizar posiciones |
| 3 | **Tarjetas de reglas / clases colgadas** con cadenas e ilustración 3D | SW 200 Purge 22.5–28 s (`NO KILLING / NO STEALING / NO GRIEFING`) · SW Ancient 480–489 s (`FARMER`, `ARMOURER`) | 5–7 s cada una | Se deslizan en bloque (3 a la vez) o una por una. Sobre tablero de madera |
| 4 | **Roster de equipos** | SW 200 Purge 128 s (`ANNUAL PURGE`, filas por equipo con cabezas) · SR 1000 78 s (`Team 12`, `Vortex`) | 3–5 s | Filas de color plano con cabezas de jugador. Sobre madera (SW) o gris GUI (SR) |
| 5 | **Calendario / eventos** con cabecera roja y slots | SR REMATCH 9.5 s (`Calendar · 9 Alive`) · SR 1000 16.5 s (`Upcoming Events`) · SR Shapeshifter 25–29 s (`Days 1–10`, slots que se llenan) | 2–4 s | Mismo componente reutilizado con distinto contenido |
| 6 | **Receta de crafteo** | SR REMATCH 4666–4668 s · SR Shapeshifter 16.5–19.5 s · SR Crafts Random 17–19 s · SW 200 Purge 44 s | 2–3 s | Gris GUI. Ingredientes entran slot a slot, ✓ o flecha, resultado. En Shapeshifter sigue un **tooltip** morado/amarillo estilo Minecraft |
| 7 | **Ítem/estructura con etiqueta sobre gameplay desenfocado** | SR REMATCH 4670 s (trim), 4673–4674 s (portal con timer `20:01 → 20:00`) | 1–2 s | Fondo blur + oscurecido, gráfico al centro |
| 8 | **Tarjeta de habilidad/mob** | SR Shapeshifter 40 s (`RED FUNGUS`), 503 s (`SUMMONER`) | ~4 s | Render 3D del mob a la izquierda, título en fuente pixel coloreada y 2–3 viñetas a la derecha. Fondo tintado por mob |
| 9 | **Roster de mobs** (grilla de cabezas) | SR Shapeshifter 4.5–6 s | ~2 s | Grilla 5×N sobre gris GUI, aparece completa |
| 10 | **Lower third `DAY N`** persistente | SR Shapeshifter todo el video (`DAY 2`, `DAY 17-19`…) | Persistente | Esquina inferior izquierda, blanco bold con sombra, cambia por día |
| 11 | **Título tipográfico palabra a palabra** | SR Crafts Random 13–16 s (`M`→`Minecraft`→`Recipes`→`Random`) | ~3.5 s | Texto blanco centrado sobre negro con fuente Minecraft. La palabra clave en arcoíris |
| 12 | **Leaderboard** `Wins · 2v2 Roulette` | SR 1000 66 s | 3–4 s | Panel gris GUI, tres filas con nombre coloreado y puntuación |
| 13 | **Transición de transformación** (shards blanco/negro) | SR Shapeshifter 1313 s | ~1 s | Cuñas radiales alrededor del centro al cambiar de mob |
| 14 | **Título de zona en el juego** (`Purge Zone` sobre barco) | SW 200 Purge 156 s | ~2 s | Texto 3D rojo/blanco en el mundo (Display Entity o plugin). No es montaje |
| 15 | **Panel de inventario real** sobre gameplay oscurecido | SR Crafts Random 5–11 s, 174–942 s (frecuente) | 2–6 s | Captura nativa del juego con fondo dim |
| 16 | **Sponsor** como bloque separado | SR REMATCH ~300 s | no medido | Look propio, otra paleta |

### 3.2 Reglas de ejecución

- **Cambio de modo visual, no overlay flotante.** El gráfico reemplaza el fondo o desenfoca y oscurece el gameplay. Nunca flota sobre escena ruidosa.
- **Entrada y salida con corte seco.** Ejemplo: SR 4668 → 4669 s y SW 479 → 479.6 s. Sin fundido largo.
- **Un gráfico = una idea.** Receta, mapa, regla, clase. Texto mínimo.
- **El gráfico se anima por dentro** (slots que se llenan, ✓, tarjetas que se deslizan). No es una imagen con fade.
- **Componentes reutilizables.** El calendario, el mapa de madera, la tarjeta colgada y la receta aparecen en varios videos y canales con contenido distinto. Es una librería chica de 6–8 plantillas.
- **Estética:** gris `#C6C6C6` con bisel (GUI de Minecraft), madera de roble, cabecera roja plana, sprites nearest-neighbor, tooltips morado/amarillo. Sword4000 es más ilustrado (marco de papel, cadenas, arte de personaje).
- **No contar** nametags, barras de vida, chat ni títulos de zona: son del juego o de plugins.

## 4. Pacing

### 4.1 Plantilla de arranque (4 variantes)

```
SpeedSilver 2023 (REMATCH)
0.0–7.3   Tráiler 3D, 4 planos
7.5–8.5   Contador 97→100
9–10      Panel inventario sobre blur
9.5+      Calendar · N Alive
16–18     "Difficulty: Normal" / "The games begin!" sobre blur
~20       Gameplay

SpeedSilver hoy (1000 Players)
0–10.5    Tráiler 3D con god rays, 5 planos
12–13.5   Contador 828→1,000 sobre multitud
15        Mapa con pines
16.5      Upcoming Events (calendario)
~19       Gameplay (multitud, caos)

Sword4000 (200 Purge)
0–15      Tráiler 3D con shaders y combate con partículas
15–21     Mapa del mundo
22.5–28   Tres tarjetas de reglas colgadas
28.5      Gameplay

SpeedSilver 2021 (Shapeshifter, reto)
0–1.5     Negro, título "In Minecraft"
3–15      Renders de mobs, roster de cabezas, pirata/faro, mobs en pose
16.5–19.5 Receta de la varita + tooltip
21–24     Isla flotante sobre cielo desenfocado
25–29     Calendario Days 1–10, slots que se llenan
40        Tarjeta de habilidad (primera)
```

### 4.2 Densidad después del arranque

- Gran parte del metraje restante es gameplay POV sin MG. Los inserts salen **cuando cambia una regla, un ítem o una amenaza**.
- En el reto de 2021 el MG es más denso: tarjeta de habilidad cada vez que se desbloquea un mob, `DAY N` constante, inventarios nativos.
- Final: en el Zombie (6028–6052 s) hay fundido a negro y plano nocturno con helicóptero, sin outro MG largo. No se observó resumen gráfico. El gancho a la secuela no se pudo confirmar sin audio.

## 5. El canal en cifras (40 videos, 4.02M subs, 0 Shorts)

| Era | Formato | Videos | Mediana de vistas | Duración |
| :--- | :--- | :--- | :--- | :--- |
| dic 2020 – mar 2021 | Manhunt con amigos | 5 | 2.9M | 24–34 min |
| feb – jul 2021 | "Minecraft, But…" (mod de reglas) | 19 | 6.4M | 13–28 min |
| jul – dic 2021 | "I Survived 100 Days…" | 4 | 16.7M | 37–68 min |
| 2022 – hoy | "100 Players Simulate…" (servidor público, 100–1000 jugadores) | 11 | 16.3M | 38–181 min |

- **Los saltos de vistas coinciden con cambios de formato, no con mejoras de edición.** El salto de ×2.6 (6.4M → 16.7M) llega con "100 Days", que además cambia el comentario en vivo por narración en off (sección 7).
- **Pico:** REMATCH (45.7M, 132 min). Los dos últimos (One Block 6.2M, Containment 5.7M) son los más bajos desde que empezó "100 Days", con el mismo formato y más duración.
- **Títulos:** 33 de 40 terminan en "…". Los torneos de 2022–2025 lo dejan. 13 de 40 llevan una palabra en MAYÚSCULAS (SHAPESHIFTER, PURGE, END, GRAND FINALE).
- **Interacción (mediana):** 2.6 % de likes y 0.09 % de comentarios por vista.
- **Producción (descripciones):** de 2 a 5 editores acreditados por video (Semit, iiLuna, Marbar, Eldi, TedsAttic). El tráiler 3D lo hacen animadores externos (CloudX/ZAMination, Spark Universe, Alumio & JackTBC). Desde 2023 los eventos corren en su propio servidor (Hoplite), que también promociona en la descripción.

## 6. Miniaturas y títulos

### 6.1 Tipos y rendimiento (los 40)

| Tipo | n | Mediana | Rango | Ejemplo |
| :--- | :--- | :--- | :--- | :--- |
| Grupo armado alrededor del avatar + logo de 3 líneas ("BATTLE ROYALE / MINECRAFT / HARDC♥RE") | 7 | 21.0M | 5.7–45.7M | REMATCH |
| Avatar + mob con logo "100 DAYS / MINECRAFT / HARDC♥RE" | 4 | 16.7M | 12.7–23.0M | Shapeshifter |
| Pantalla partida "PEACE \| WAR" o "PEACE \| CHAOS" | 4 | 13.1M | 9.9–18.0M | Civilization |
| Captura POV con HUD (ítem o mundo raro, sin texto) | 3 | 10.3M | 6.4–11.5M | Multi Tools |
| Ítem en 3D + tooltip morado de Minecraft + flecha roja curva | 14 | 5.6M | 2.2–14.4M | Knockback 1000 |
| Rótulo de modo sobre escena ("Spawnpoint: END", "Mobs: Hostile") | 8 | 3.3M | 2.1–6.5M | Manhunt |

Lectura: el tipo de miniatura va atado al formato. No se puede separar su efecto del de la era.

### 6.2 Reglas observadas

1. **Avatar mascota constante desde 2021:** piel blanca con la boca negra abierta. Aparece en 11 de las 15 miniaturas desde "100 Days". Solo faltan las 4 de Civilization, que muestran a los jugadores.
2. **Contraste de escala o de número:** avatar solo frente a un escuadrón, a una horda o a un mob grande.
3. **Logo de 3 líneas fijo como marca de serie:** las 6 miniaturas de torneo repiten composición, paleta y logo. Solo cambian el arma y la etiqueta (`FINALE` en amarillo, inclinada).
4. **Retos de mecánica (2021):** el ítem se explica en la miniatura con un tooltip de Minecraft (título en rosa, efecto en blanco, palabra clave en amarillo) y una flecha roja gruesa que une el ítem con su efecto.
5. **Sin caras de reacción ni texto fuera del logo.** Las palabras de la miniatura nunca repiten el título.
6. **Contraejemplos:** los rótulos planos sobre escena del Manhunt (2.1–3.7M) y la gallina con tooltip (2.2M).

Referencias: `speedsilver-sword4000/thumbs/` (12 miniaturas con vistas en el nombre y 3 mosaicos del canal).

## 7. Hooks y narración

### 7.1 Fórmula de hook por era (primeros 45 s de las 37 transcripciones)

| Era | Estructura | Pedido de suscripción |
| :--- | :--- | :--- |
| "Minecraft, But…" | *Cold open* de 3–8 s con un momento caótico (5 de 17) **o** pregunta al espectador ("Are you tired of…", "Have you ever wanted…", 5 de 17) → "Okay, this is Minecraft but X" → regla y un ejemplo absurdo ("una pico de madera podría dar 1 000 encendedores") → "Can I beat Minecraft…? Stay tuned to find out" → suscripción → "without any more delay, let's go" | **En el hook, 0:18–0:40, en 22 de 22** (Manhunt y "Minecraft, But…" con subtítulos). Con un dato ("90 % de ustedes no están suscritos", "únete al club before 500K", "es gratis y puedes cambiar de opinión") |
| "100 Days" | "I spent 100 days in Minecraft as X" → reglas → meta en 3 jefes → "Will I survive long enough? Stay tuned" → directo a "Day one" | Fuera del hook, en 6–11 min |
| Civilization | "Imagine if X was recreated in Minecraft with A, B and 100 players split into three…" → "Well today I created a public server…" → eventos que vienen → "hardcore: one life" → doble pregunta → "Welcome to the story of X" + logo | 8–12 min |
| Torneos | "Imagine living on the deadliest Minecraft server with 100 other players setting traps, building fortified bases and hunting for kills. Well today I'll be trying to survive for the next week…" → "Will I be the last one standing, and which players will I encounter along the way?" → "With just one life, I was about to enter the toughest challenge" | 13–29 min |

- **El texto del hook de torneo se copia casi palabra por palabra** en REMATCH, FINALE, GRAND FINALE y One Block. Desde 2024 suma un superlativo: "the most insane story arc I have ever experienced, you genuinely do not want to miss any of this video".
- **El hook dura 25–45 s y lleva el tráiler 3D encima** (sección 4.1). En los torneos termina en la primera acción con riesgo (correr desde la cornucopia).

### 7.2 La narración en off en pasado es el cambio que más pesa

Densidad por cada 1 000 palabras. Narración = "I then", "eventually", "luckily", "however", "which was". En vivo = "oh my", "bro", "dude", "wait", "come on".

| Era | Narración | En vivo | Palabras/min | Huecos > 2 s |
| :--- | :--- | :--- | :--- | :--- |
| Manhunt | 0.0–0.8 | 15–54 | 114–168 | 19–43 % |
| "Minecraft, But…" | 0.0–1.0 | 7–18 | 202–248 | 0–10 % |
| "100 Days" | 0.6–4.7 | 0.0–5.6 | 221–247 | 1–3 % |
| Simulate / torneos | 2.3–6.0 | 1.7–9.6 | 182–201 | 7–15 % |

- **Manhunt (las menos vistas):** conversación en vivo con amigos, con muchos silencios.
- **"Minecraft, But…":** comentario en vivo, pero con jump cut en cada pausa: menos del 2 % de huecos en 12 de 17 videos y hasta 248 palabras/min.
- **"100 Days":** voz en off grabada después, en pasado ("I then…", "luckily…"), casi sin clips en vivo (0.0–0.2 en Shapeshifter).
- **Torneos:** la narración en off lleva la historia y los clips en vivo (gritos, peleas, negociaciones) entran como prueba. Deja 7–15 % de huecos para música y acción.

**Conectores de giro.** En las 366 000 palabras del canal, "however" sale 324 veces, "luckily" 174 y "unfortunately" 33. La historia avanza alternando revés y rescate ("unfortunately it was only a one vein, shortly after though I found a five vein").

### 7.3 El corte sigue a la narración

Mediana desde la palabra al corte siguiente (8 videos, ±0.5 s de error del ASR):

| Palabra | n | Mediana | Corte en < 1 s |
| :--- | :--- | :--- | :--- |
| "which was" (cierra una acción narrada) | 57 | 1.6 s | 25 % |
| "I then" (anuncia la acción siguiente) | 216 | 1.8 s | 37 % |
| "what the" (reacción en vivo) | 93 | 2.1 s | 30 % |
| "however" | 215 | 2.4 s | 27 % |
| *Momento al azar (control)* | 2400 | 2.5 s | 27 % |
| "oh no" | 84 | 2.9 s | 26 % |
| "luckily" | 117 | 3.2 s | 21 % |
| "bro" (reacción en vivo) | 105 | 3.7 s | 20 % |

En la narración, la imagen salta a lo que la voz acaba de anunciar: "I then…" corta en 1.8 s y 37 % antes de 1 s. Las reacciones en vivo sostienen el plano más que el azar ("oh no" 0.5 s más, "bro" 1.2 s más) para que se vea qué pasó. Es al revés que en dimaxxing, donde el corte no sigue a la palabra (dimaxxing-style.md, 4.1).

### 7.4 Patrocinio, suscripción y cierre

- **Patrocinador entre 2:46 y 5:09** en 9 de los 15 videos desde "100 Days" (World of Tanks, Genshin, Honkai Star Rail). Detectado por frase, así que puede faltar alguno. Entra con "before we continue" y sale con corte seco a la historia.
  - REMATCH 4:48: el logo del sponsor aparece en un cuadro colgado dentro del mundo de Minecraft, la cámara entra en él y pasa a su metraje.
  - El minuto del sponsor es el de más cortes en REMATCH y Purge (33–38 cortes/min).
- **Suscripción a mitad del video** (4–14 min en 2021–2023, 22–29 min en 2024–2025), siempre con la misma lógica: "estos videos tardan muchísimo, más del 90 % no está suscrito, si un 5 % le da al botón llegamos a X". En Civilization va con una tarjeta animada (sección 9).
- **Cierre de 10–15 s:** "that's where the story comes to an end" → pide comentarios o una secuela → "check out my other videos on screen". Sin resumen gráfico.

## 8. Comedia

### 8.1 Verbal

SpeedSilver no es un canal de chistes. El humor sale de la historia y de su tono:

1. **Subestimación en la narración:** "which was kind of unlucky", "pretty crazy right?", "that's fun" dicho en un desastre.
2. **Clip en vivo como remate de una frase narrada:** "decidí desconectarme también… *ah, just kidding*, me quedé para preparar una trampa".
3. **Autocrítica en el hook:** "why do we think this is a good idea?"
4. **Absurdo del juego señalado:** "every mob in my videos just spins around, okay, we're not gonna question it".
5. **Traiciones y bromas entre jugadores:** "I'm infected… I'm just kidding, it was a prank" (Containment 82:37).
6. **Ejemplo exagerado al explicar una regla:** "a simple wooden pickaxe could be the recipe for 1 000 lighters".

"Kidding" aparece en 25 de 37 videos. La densidad de chistes es bastante menor que en dimaxxing **(inferido)**.

### 8.2 Visual: cómo se edita un chiste

> **Método:** 36 remates (6 por video en End, Purge, Containment, Shapeshifter, Civilization y REMATCH, repartidos a lo largo de cada uno). Tiras de 6 s a 4 fps.

| Qué se ve | Tramos | Dónde |
| :--- | :--- | :--- |
| POV crudo con jump cuts, sin zoom, texto ni efecto | 26 | Todos los videos |
| Inserto narrativo justo después de un "however" o "unfortunately" (mapa con flecha, tarjeta de evento, anuncio de Discord) | 5 | Purge 65:30, 82:42 · Containment 81:41, 102:12 · Civilization 1:08 |
| Subtítulo quemado con la palabra de la reacción | 4 | Civilization 7:05 ("terrible"), 19:30, 25:42, 27:42 |
| Gag dentro de un gráfico | 1 | Shapeshifter 8:23–8:26 |

**Técnicas:**

| # | Técnica | Ejemplo | Cómo se arma |
| :--- | :--- | :--- | :--- |
| H1 | **La viñeta extra** | Shapeshifter 8:23 → 8:26 | La tarjeta de habilidad (`SUMMONER`) lista 3 poderes serios. Un beat después entra una cuarta viñeta absurda ("- Being vegetarian") y luego se le suma un "?". El remate es texto dentro del gráfico |
| H2 | **Subtítulo como remate** | Civilization 7:05–7:08 ("oh this- / this was / terrible / what"), 27:42 | Subtítulos de 1–3 palabras sincronizados con la voz. La palabra de la reacción queda sola en pantalla. Las amenazas van en otro color ("made you the leader… get over here or you're dead" en rosa) |
| H3 | **El giro se ve en un inserto** | Containment 81:41 (captura del Discord del staff: "zombified players will no longer be able to talk…") | El "however" de la narración lo confirma un documento en pantalla: anuncio, mapa con la flecha del ataque, tarjeta de evento |
| H4 | **Reacción sin tratamiento** | Containment 82:37 (broma del infectado), REMATCH 76:41 | La reacción en vivo va sobre el POV tal cual. El corte espera 0.5–1.2 s más que el azar (7.3) |

**Lo que no usa** (no apareció en los 36 tramos ni en las hojas de 9 videos): zoom de impacto, *shake*, cámara lenta, memes externos, emojis, stickers ni efectos de sonido visuales. Las peleas (REMATCH 88:00, GRAND FINALE 104:00, a 2 fps) son POV con jump cuts cada 1–2 s, sin efectos.

**Reglas para nuestra edición:**

1. El chiste gráfico va dentro de una plantilla que ya existe (viñeta extra en una tarjeta), no en un overlay aparte.
2. Cada "sin embargo" de la narración se ilustra con un documento en pantalla: mapa, anuncio o tarjeta.
3. Las reacciones en vivo se dejan sin efecto y se sostienen 1 s.
4. Si hay subtítulos, la palabra del remate va sola y las amenazas o los antagonistas en otro color.

Frames: `speedsilver-sword4000/humor/` (4) y `speedsilver-sword4000/mg/ss-mg_civ_7m07s_subtitulo-palabra.jpg`.

## 9. Pacing medido y nuevos motion graphics

### 9.1 Cortes, palabras y loudness (9 videos completos)

| Video | Año | Vistas | Dur. | Plano medio | Mediana | 1er min | Pal./min | LUFS | LRA | True peak |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Crafts Random | 2021 | 14.4M | 16 min | 2.6 s | 1.7 s | 8.6 s* | sin subs | −13.5 | 3.6 | +0.2 |
| Shapeshifter | 2021 | 23.0M | 38 min | 3.2 s | 2.1 s | 3.3 s | 248 | −15.7 | 2.0 | 0.0 |
| End | 2021 | 19.4M | 69 min | 3.4 s | 2.1 s | 3.0 s | 229 | −17.2 | 4.2 | +0.6 |
| Civilization | 2022 | 18.0M | 41 min | 3.3 s | 2.3 s | 3.0 s | 189 | −16.1 | 5.8 | +1.1 |
| Purge | 2023 | 31.7M | 114 min | 4.0 s | 2.4 s | 2.7 s | 183 | −16.2 | 8.4 | +0.8 |
| REMATCH | 2023 | 45.7M | 132 min | 3.5 s | 2.0 s | 3.2 s | 199 | −16.0 | 8.2 | +1.2 |
| GRAND FINALE | 2024 | 21.0M | 182 min | 3.3 s | 1.9 s | 2.5 s | 190 | −17.0 | 9.0 | +0.9 |
| One Block | 2025 | 6.2M | 129 min | 4.0 s | 2.2 s | 2.7 s | 186 | −16.1 | 10.1 | +1.1 |
| Containment | 2026 | 5.7M | 150 min | 4.3 s | 2.3 s | 3.0 s | 194 | −16.2 | 7.9 | +1.3 |

\* Crafts Random abre con un título palabra a palabra sobre negro (0–16 s) que la detección no corta.

- **Mediana de plano de 1.7–2.4 s en todas las eras.** El ritmo de corte no cambió con el formato: cambió la voz.
- **El final no se acelera en los torneos:** el último 10 % queda en 10–17 cortes/min, igual o por debajo del promedio. Solo Shapeshifter (22.2/min) y Civilization (20.8/min) cierran más rápido. Los torneos van en olas de 10 a 23 cortes/min por tramo.
- **Los minutos más cortados** (33–40 cortes/min) son el sponsor, los montajes de mejoras en GUI (End 25:00–25:42: un tooltip cada 0.5–1 s) y las peleas.

### 9.2 Motion graphics que no estaban en el catálogo (3.1)

| # | Patrón | Dónde | Cómo |
| :--- | :--- | :--- | :--- |
| 17 | **Carteles de reglas "se busca"** también en SpeedSilver | Purge 0:11–0:15 | Tres carteles de papel sobre madera (`NO TRESPASSING`, `NO STEALING`, `NO KILLING`), cada uno con retrato y pena ("you will spend a DAY in prison"). Entran deslizándose |
| 18 | **Contorno blanco que dibuja una estructura** | Purge 0:20–0:21 | Línea blanca y amarilla que recorre el castillo sobre el plano real, como un plano de obra |
| 19 | **Botón `Difficulty: Normal → Hardcore` con cursor** | Purge 0:25, Civilization 0:34, One Block 0:31, GRAND FINALE 0:27 | Botón gris de Minecraft sobre gameplay desenfocado. El cursor entra, hace clic y el texto cambia a rojo. Está en los 5 Simulate de la muestra |
| 20 | **Pila de "X joined the game"** | Civilization 0:08–0:09 · también bajo los contadores | Chat nativo ampliado a la izquierda, líneas que se apilan rápido |
| 21 | **Botón `Multiplayer` sobre un planeta de bloques** | Civilization 0:00–0:01 | Abre el *cold open* con el menú del juego como metáfora |
| 22 | **Logo de serie al cerrar el *cold open*** | Civilization 0:43–0:45 (`MINECRAFT CIVILIZATION` con barrido de luz) | Tipografía del logo de Minecraft en dos colores, luego negro de 1 s |
| 23 | **Tarjeta de capítulo o evento** | Civilization 9:16–9:23 (`TOWN BUILDING`) · Purge 65:30 (`EVENT · PURGE COLLECTOR` con ruleta de cabezas) | Render 3D a la izquierda, título en fuente pixel y viñetas que entran **una por una** a la derecha. ~7 s. Mismo esqueleto que la tarjeta de habilidad (#8) |
| 24 | **Votación en GUI** | Civilization 9:23 | Banderas de facción con botón verde `VOTE` debajo |
| 25 | **Tarjeta de suscripción animada** | Civilization 9:45–9:51 | Tarjeta del canal con contador de suscriptores que sube, cursor que hace clic en `Subscribe`, cambia a `Subscribed` y luego clic en la campana. Sale encogiéndose. Sigue una píldora con el usuario de Twitter |
| 26 | **Subtítulos quemados palabra a palabra** | Civilization, todo el video | 1–3 palabras, blanco con contorno negro, abajo al centro. Rosa o rojo para amenazas. **No aparecen** en End, Purge, REMATCH, GRAND FINALE, One Block ni Containment |
| 27 | **Sponsor en un cuadro dentro del mundo** | REMATCH 4:48–4:51 | Logo en un cuadro colgado en una pared de Minecraft, *push-in* y paso a su metraje |
| 28 | **Montaje de mejoras en GUI** | End 25:00–25:42 | Cortes de 0.5–1 s entre la mesa de encantamientos y los tooltips de cada mejora |
| 29 | **Captura de Discord** | Containment 81:41 | Anuncio del staff sobre gameplay oscurecido. Es un giro de trama (H3) |
| 30 | **Mapa con flecha roja que se dibuja** | Purge 0:40–0:42, 82:40 · Civilization 1:11 | Se apoya en el mapa (#2). La flecha crece hacia el destino y el mapa sale encogiéndose hacia el plano siguiente |
| 31 | **Ítem sobre blur en plena pelea** | REMATCH 88:20 | Mismo modo que #7, dentro de un combate |

Los títulos de fase ("Underground Phase Unlocked!", "Pods Unlocked! Run to the centre!", One Block 0:16 y 0:36) son del plugin de su servidor, no de montaje.

Frames: `speedsilver-sword4000/mg/ss-mg_*` (20).

## 10. Sonido y música

| Video | LUFS | LRA | True peak | Cama bajo la voz | Huecos en silencio | Etiquetas [Music] del ASR |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Shapeshifter | −15.7 | 2.0 | 0.0 | 3.1 dB* | 1.7 % | 4 |
| End | −17.2 | 4.2 | +0.6 | 3.8 dB* | 0.2 % | 3 |
| Civilization | −16.1 | 5.8 | +1.1 | 4.4 dB* | 0.2 % | 7 |
| Purge | −16.2 | 8.4 | +0.8 | 9.1 dB | 1.9 % | 46 |
| REMATCH | −16.0 | 8.2 | +1.2 | 11.3 dB | 3.0 % | 17 |
| GRAND FINALE | −17.0 | 9.0 | +0.9 | 13.5 dB | 5.9 % | 23 |
| One Block | −16.1 | 10.1 | +1.1 | 14.2 dB | 5.4 % | 81 |
| Containment | −16.2 | 7.9 | +1.3 | 10.6 dB | 3.4 % | 93 |

\* Con voz en off continua a más de 220 palabras/min, los huecos entre palabras son demasiado cortos para separar la cama de la voz. Esos valores no son fiables.

- **Más fuerte y más comprimido que dimaxxing:** −15.7 a −17.2 LUFS (dimaxxing: −16.5 a −21.8).
- **True peak por encima de 0 dBTP en 7 de 9.** Hay *clipping* en la subida. No copiar.
- **La narración en off de 2021 es una pared:** LRA de 2.0–4.2 LU. Los torneos abren a 8–10 LU porque dejan respirar peleas y música.
- **Cama 9–14 dB bajo la voz en los torneos** (dimaxxing: 9–17 dB).
- **Música sola en los montajes:** el ASR marca entre 46 y 93 tramos sin voz con música en Purge, One Block y Containment.
- **Ninguna de las 40 descripciones lista música** (dimaxxing lista 231 temas). Qué temas usa y los SFX de recetas, contadores y clics de cursor quedan para Antigravity con el MP4.

## 11. Estructura del video largo

- **Capítulos:** un evento o giro cada 1.5–3 min (Civilization: 16 capítulos en 41 min; Jurassic: 26 en 38 min; Knockback 1000: 16 en 24 min). Los nombres son eventos del servidor ("Hunger event", "King election", "The pig mafia tax").
- **Calendario de eventos (#5) como esqueleto:** se presenta en el hook y cada evento abre un capítulo con su tarjeta (#23).
- **Orden fijo:** hook con tráiler (0–45 s) → primera acción con riesgo → sponsor (3–5 min) → historia → suscripción (4–29 min) → clímax → cierre de 10–15 s.

## 12. Diferencias con dimaxxing (medidas)

| | SpeedSilver | dimaxxing |
| :--- | :--- | :--- |
| Voz | Narración en off en pasado + clips en vivo como prueba | Comentario en vivo de personaje |
| Palabras/min | 183–199 (torneos), 221–248 (2021) | 178–211 |
| Mediana de plano | 1.7–2.4 s | 2.0–3.9 s |
| Corte respecto a la palabra | Sigue a la narración ("I then" → 1.8 s) | Independiente de la palabra |
| Comedia visual | Dentro de plantillas (viñeta extra, subtítulos, insertos de giro) | Zooms, prueba en pantalla, corte a la revelación |
| Loudness | −15.7 a −17.2 LUFS, TP hasta +1.3 | −16.5 a −21.8 LUFS |
| Música | Sin créditos, sola en montajes | 231 temas listados, meme y OST |
| Miniatura | Render 3D con logo de serie fijo | Ilustración pintada con mascota |

## 13. Acciones para el proyecto

1. **Blender:** construir el tráiler de arranque con la receta de la sección 2.4.
2. **Plantillas MG** (solo 6–8, reutilizables, en `assets/hud-templates/`):
   - Mapa sobre madera con pines · Tarjeta colgada (regla/clase/mob) · Roster con cabezas
   - Calendario con cabecera roja · Receta + tooltip · Contador `N → M`
   - Lower third `DAY N` · Título palabra a palabra sobre negro
3. **Nuevos patrones** para `mc-animation-patterns.md`: `D6` Tarjeta colgada, `D7` Mapa sobre madera, `E1` Modo blur (gameplay desenfocado + gráfico), `E2` Transición de transformación, `C6` Leaderboard/Roster.
4. **Regla de edición:** inserts de 1–7 s, entrada y salida en corte, gráfico animado por dentro.
5. **Pendiente para Antigravity (requiere escuchar):** qué temas musicales usa y los SFX de recetas, contadores, clics de cursor y transiciones. Lo medible ya está en la sección 10.
6. ~~Pendiente (no visto): cadencia de cortes, zoom/shake en kills y subtítulos~~ → resuelto en las secciones 8.2, 9.1 y 9.2: cortes de 1.7–2.4 s de mediana, sin zoom ni *shake* en peleas, subtítulos solo en Civilization.
7. **Guion (`script-structure`, `script-retention`):** narración en off en pasado con conectores de giro ("sin embargo", "por suerte", "por desgracia") y clips en vivo como prueba. Para videos largos, un evento por capítulo cada 1.5–3 min, anunciado en un calendario desde el hook.
8. **Hook:** usar la plantilla de torneo (sección 7.1). Para retos de mecánica, la de "Minecraft, But…" con un ejemplo absurdo de la regla. El pedido de suscripción va a mitad del video, no en el hook.
9. **Montaje (`video-pacing-edit`):** cortar a lo que la narración anuncia ("y entonces…" → corte en menos de 2 s). Sostener 1 s las reacciones en vivo. Peleas en POV con jump cuts de 1–2 s y sin efectos. Montajes de mejoras en GUI a 0.5–1 s por tooltip.
10. **MG nuevos para `mc-animation-patterns.md`:** `E10` Botón `Difficulty` con cursor, `E11` Tarjeta de suscripción animada, `E12` Sponsor en un cuadro del mundo, `D9` Tarjeta de evento con viñetas una a una (admite la viñeta extra como gag), `D10` Contorno blanco sobre estructura, `C7` Subtítulos palabra a palabra con color por hablante.
11. **Audio (`master-audio.ps1`):** −16 LUFS y cama 9–14 dB bajo la voz como en los torneos, pero true peak ≤ −1 dBTP. No copiar sus +0.6 a +1.3. Dejar la música sola en los montajes.
12. **Miniaturas (`video-variants`):** avatar mascota fijo, contraste de escala contra un grupo o un mob, y logo de serie de 3 líneas que se repite en toda la serie. Para retos de mecánica, ítem + tooltip + flecha roja. Evitar los rótulos planos sobre escena (los peores del canal).
