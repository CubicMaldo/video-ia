# Análisis de referencia: `@voxlo.mp4` — *Time Only Moves When He's Here*

> **Origen:** `https://www.instagram.com/reel/Dgn99T8TyYn/`
> **Fecha de subida:** 2026-12-06 · **Métricas al capturar (2026-12-22):** 234,011 likes · 578 comentarios
> **Enfoque de la referencia:** Estructuración de idea, guion, gags e ideas narrativas para videos cortos/medianos de Minecraft.
> **Método:** Descarga local con `yt-dlp`, análisis con `ffprobe`/`ffmpeg` (loudness EBU R128, detección de cortes `scene > 0.22`, contact sheets), transcripción local (`whisper`, 569 palabras). Los archivos multimedia locales viven en `references/voxlo/` (en `.gitignore`).

## 1. Ficha técnica y ritmo

| Métrica | Valor |
| :--- | :--- |
| Formato | `1080×1920` (9:16 vertical), `30 fps`, SDR |
| Duración | `162.24 s` (`2:42`) |
| Loudness | `-14.1 LUFS` · `LRA: 5.3 LU` (muy comprimido y parejo para Reel/Short) |
| Palabras / ritmo | `569` palabras · **`210 palabras/min`** (con un tramo mudo de acción de ~17 s en `108.7–125.9 s`, la parte narrada ronda ~235 pal/min) |
| Cortes (`scene > 0.22`) | `135` detecciones (**49.9 cortes/min**, plano medio **1.19 s** incluyendo flashes de relámpagos; ~40–45 cortes reales/min) |
| Subtítulos | Palabra por palabra en pantalla, fuente pixel de Minecraft blanca con sombra dura, centrados en el tercio inferior |

## 2. La idea central (Premisa de oro)

**Fórmula:** *Una mecánica técnica invisible de Minecraft, reinterpretada desde el punto de vista ingenuo de un NPC que no sabe que está en un juego.*

En este caso:
- **Mecánica real:** *Loaded chunks / random ticks / jugador AFK / cerrar sesión y volver años después (jugador que olvidó cómo jugar)*.
- **Lente narrativo:** Un aldeano niño que solo ve a "el extraño" (Steve) y cree que **el tiempo solo se mueve cuando él está cerca**.
- **Por qué funciona:** Convierte algo que todo jugador da por sentado (dejar al perro sentado, tener un cultivo que no crece si te vas, poner un cartel `brb`, dejar una casa a medio construir, abrir un mundo viejo y no recordar los controles) en **mitología poética con humor seco**.

## 3. Estructuración del guion (7 actos en 2:42)

| Tramo | Tiempo | Acto / Función | Qué ocurre |
| :--- | :--- | :--- | :--- |
| **1. Cold open + Gancho** | `0:00–0:09` | Regla + amenaza + misterio | *"Time only moves when the stranger is here."* Se va con una mano verde (zombi) cerca de la hermana. Parpadea y vuelve, *"but he wasn't the same man"*. |
| **2. Reglas del mundo (con gags)** | `0:09–0:36` | Explicar la mecánica con ejemplos concretos | Cuando cruza la puerta, todo se congela. Hermana Nell tropieza con un pollo al mediodía y aterriza a medianoche. La abuela lleva 9 años contando un cuento. Nell tiene 4 desde siempre (*"She still bites"*). El trigo solo crece si él mira una pared (*"The priest says he's praying"*). |
| **3. Rutina y símbolos (setup)** | `0:36–1:04` | Plantar objetos que pagarán al final | El niño anota todo en un libro durante 9 años. El perro lleva sentado en el pozo desde antes de que el niño naciera. A las afueras hay media pared (sin terminar) con un cartel de tres letras: **`brb`**. |
| **4. Incidente / Regreso** | `1:04–1:36` | Retomar el cold open | Lluvia, zombis en la iglesia, Steve desaparece sin cruzar la puerta y reaparece congelado en el tiempo. El jugador actual **olvidó cómo jugar**: se queda quieto, mira sus manos, falla golpes, **pone un bote en el techo**. |
| **5. Interacción / Payoff del libro** | `1:36–1:49` | El niño le "enseña" a ser él | Abre su cuaderno dibujado a mano. Página 1: saltar sin motivo → Steve salta. Página 2: golpear lo más cercano → Steve lo imita. Un zombi lo empuja del techo (*"I hadn't got to the page about falling. He had."*). |
| **6. Clímax visual (sin voz)** | `1:49–2:06` | `~17 s` sin narración | Secuencia de acción/tensión en la lluvia y la iglesia hasta que llega la mañana. El silencio de voz resalta el peso del momento. |
| **7. Resolución y doble callback** | `2:06–2:42` | Recompensar todo lo plantado | Steve *camina* en vez de saltar (lento, nostálgico). Mira la media pared `brb`. Acaricia al perro y **el perro se levanta** después de 9 años. Esa noche lo sienta, deja otro cartel `brb` y desaparece. Giro final demoledor: *"I think it means sit. He says it to the dog. He doesn't know he says it to all of us."* |

## 4. Transcripción por beats (resumen fiel de líneas clave)

> Transcripción automática `whisper` en inglés (corrección obvia: `"weed"` → `"wheat"`). Tramo `108.7–125.9 s`: sin voz (acción).

- `00:00.88` — *"Time only moves when the stranger is here. One night he left with a green hand this close to my sister. I blinked and he was back. But he wasn't the same man."*
- `00:08.94` — *"You see, when he walks out of the gate we stop. All of us. My sister Nell tripped over a chicken at noon once. She landed at midnight. Nobody feels it. You blink and it's later."*
- `00:23.78` — *"My grandmother has been telling me one story for nine years. Nell has been four for all of them. She still bites. Our wheat only grows while he's near it. So some nights he stands in the field till morning staring at a wall. The priest says he's praying."*
- `00:36.10` — *"Me, I follow him around. I write down everything he does. Nine years of it. And in nine years he has never once said goodbye. He just goes."*
- `00:43.70` — *"He has a dog. He told it to sit by the well before I was born. It has never once stood up."*
- `00:53.28` — *"At the edge of the village there's half a wall. He didn't build it. There's a sign on it. Three letters. B-R-B. My grandmother says it's how his kind say goodbye. Then why does he put a torch on it every night?"*
- `01:04.14` — *(Regreso en la lluvia)* *"The green ones came out of the dark all at once... He looked at his own hands. Like he was counting them. He swung at one of them and missed. Then he put a boat on the roof. He had forgotten how to be him."*
- `01:36.32` — *"I hadn't. So I opened my book. Page one. I jumped. For no reason. He looked down at me. And he jumped. Page two. I hit the nearest thing as hard as I could. So did he. Then one of them knocked him off the church. I hadn't got to the page about falling. He had."*
- `01:48.68–02:05.90` — *(Secuencia visual de acción y amanecer sin narración)*
- `02:05.90` — *"Then he lay down and it was morning. But he walked. He has never walked anywhere... He put his hand on the dog's head. And it stood up. It followed him all day. He didn't jump once. I think that was so it could keep up."*
- `02:28.40` — *"That night he sat it back down. Slowly. He put a sign in the ground beside it. Three letters. Then he was gone. My grandmother says it means goodbye. I don't think so. I think it means sit. He says it to the dog. He doesn't know he says it to all of us."*

## 5. Catálogo de gags y recursos narrativos

### Gags verbales (humor seco / deadpan)
1. **Consecuencia absurda de una regla literal:** *"My sister Nell tripped over a chicken at noon once. She landed at midnight."*
2. **Remate corto que aterriza una frase poética:** *"Nell has been four for all of them. **She still bites.**"* (y luego paga en el clímax: *"Nell is four. **She bit it.**"*).
3. **Malentendido religioso/cultural de un hábito gamer:** El jugador está AFK mirando una pared para que crezcan los cultivos → *"The priest says he's praying."*
4. **Mecánica de juego tratada como ritual/idioma antiguo:** `brb` → *"My grandmother says it's how his kind say goodbye."*
5. **Jugador oxidado descrito como amnesia heroica:** Pulsar teclas equivocadas → *"He swung at one of them and missed. Then he put a boat on the roof. He had forgotten how to be him."*
6. **Tutorial involuntario de Minecraft como profecía:** *"Page one. I jumped. For no reason."* / *"Page two. I hit the nearest thing as hard as I could."*
7. **Punchline oscuro/rápido antes del silencio:** *"I hadn't got to the page about falling. He had."*

### Gags visuales y de montaje
1. **Pantalla a negro literal** (`00:16`) en la palabra `"blink"`.
2. **Congelación en el aire con ciclo día→noche** (`00:12–00:14` y `00:24–00:28`): plumas flotando y cielo en *hyperlapse* detrás de aldeanos inmóviles.
3. **Letra gigante a pantalla completa** (`00:56`) con `b` → revelación del cartel `brb` (`01:00`).
4. **Cuaderno dibujado a mano estilo niño** (`01:36–01:40`): hojas pixel con monigotes de Steve ("NOTHING") e instrucciones absurdas.
5. **Cambio de lenguaje corporal como storytelling:** al principio Steve *siempre* salta al correr (*sprint-jumping*); al final **camina** (*"He has never walked anywhere"* / *"so it could keep up"*).

## 6. Reglas reutilizables para nuestros guiones

1. **Una sola regla técnica real de Minecraft** convertida en experiencia emocional desde un NPC o un testigo (aldeano, perro, golem, zombi, creeper, esqueleto).
2. **Triángulo de callbacks:** plantar 3 detalles cotidianos en el primer minuto (aquí: Nell muerde, el libro, el perro + `brb`) y cobrarlos todos en el último minuto.
3. **Alternar frase poética → remate seco** para evitar que el texto se vuelva cursi o pesado.
4. **Mostrar un hábito real de jugador sin nombrarlo** (AFK farming, sprint-jumping, poner un bote por error en el techo, olvidar controles tras años sin abrir el mundo, cartel `brb`).
5. **Dar un respiro visual de 10–17 s sin voz** en el clímax antes del cierre emocional.
6. **Última línea que reinterpreta un símbolo del inicio** (`brb` = *goodbye* → *sit*).

## 7. Semillas de ideas derivadas (para futuros episodios)

- **Perspectiva del Iron Golem:** cree que su único propósito es proteger a los aldeanos de un dios impredecible que a veces lo repara con lingotes y otras lo empuja a un agujero de 3 bloques por hierro.
- **Perspectiva de una oveja de una granja de lana:** nunca ha visto el pasto ni el cielo fuera de un cubo 1×1, pero una vez al día el mundo se tiñe de colores por una tijera mágica.
- **Perspectiva del Creeper tímido / "Error de diseño":** el rumor entre monstruos de que antes era un cerdo y solo quiere acercarse para pedir ayuda, pero todos gritan cuando escucha su propio siseo.
- **Perspectiva del caballo abandonado en el Nether / chunk lejano:** igual que el perro del pozo, recuerda los saltos con su dueño hasta que dejó de volver a por él.
- **Perspectiva del aldeano bibliotecario que nunca es elegido:** años rompiendo y poniendo el atril delante de su cara (*rerolling trades*) hasta que finalmente dice algo que el extraño aprueba.
