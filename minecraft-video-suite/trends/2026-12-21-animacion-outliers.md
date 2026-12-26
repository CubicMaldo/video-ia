# Scouting de Outliers — Animaciones de Minecraft (2026-12-21)

Investigación de contenido basada en **outliers reales** usando el motor de [`_shared/tools/trend-scout.py`](../../_shared/tools/trend-scout.py) (`score = vistas / mediana de los demás videos recientes del mismo canal y formato`, con filtro de `% likes`, `min_views >= 10,000` y lista anti-slop `_exclude`), combinada con los sistemas de replicación y hooks del repositorio:
- [`_shared/skills/ig-growth-mckeaveney/SKILL.md`](../../_shared/skills/ig-growth-mckeaveney/SKILL.md) (Trend Jacking S-tier, `Hook → Buildup → Payoff`, 7 tipos de hook, 3 E, Trial Reels)
- [`.agents/skills/mc-explainer/references/topics.md`](../.agents/skills/mc-explainer/references/topics.md) (Regla *players have to WANT it*, *Guess Test* y formatos probados)
- [`_shared/skills/script-hooks/SKILL.md`](../../_shared/skills/script-hooks/SKILL.md), [`script-structure`](../../_shared/skills/script-structure/SKILL.md) y [`script-retention`](../../_shared/skills/script-retention/SKILL.md)
- [`references/dimaxxing-style.md`](../references/dimaxxing-style.md) y [`.agents/skills/mc-style-speedsilver/SKILL.md`](../.agents/skills/mc-style-speedsilver/SKILL.md)

> **Alcance y transparencia:** Se analizaron **YouTube** (243 canales generales + 221/223 de animación + 8 referentes), **TikTok** (98 videos vía Apify `clockworks~tiktok-scraper`) e **Instagram Reels** (11 Reels vía Apify `apify~instagram-hashtag-scraper`). **Reddit** devolvió `HTTP 408 Request Timeout` en el actor de Apify. En la inspección profunda individual de algunos videos de YouTube, `yt-dlp` recibió verificación anti-bot, por lo que sus cifras provienen de sus feeds RSS oficiales sin evadir el bloqueo.

---

## 1. Mapa de Outliers Verificados (YouTube + TikTok + Instagram Reels)

### C. Outliers recientes de TikTok e Instagram Reels (Apify, 2026-12-21)

#### TikTok (`score = vistas / max(seguidores, 1000)`)

| Score | Vistas | Seguidores | Edad | Autor | Premisa / Caption | Link |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **276.1×** | 2,200,000 | 7,968 | 65.8 d | `dreadvenomx_officail` | *"Bro had ONE simple goal… JUST LET HIM SLEEP"* (no poder dormir en Minecraft) | [Ver](https://www.tiktok.com/@dreadvenomx_officail/video/7697530451581275393) |
| **178.8×** | 322,200 | **1,802** | 14.3 d | `bellring3d` | **Animación 3D:** Los aldeanos ven al jugador (Steve) como un monstruo incomprensible que aterroriza el pueblo | [Ver](https://www.tiktok.com/@bellring3d/video/7716648671768612103) |
| **178.4×** | 722,400 | 4,050 | 196.6 d | `ramenguy235` | *"Bro had ONE job..."* (`#minecraftcinematic #minecraftmeme`) | [Ver](https://www.tiktok.com/@ramenguy235/video/7649015770416106772) |
| **145.0×** | 145,000 | **835** | 15.6 d | `kaidoxmc1` | *"Absolute hell rendering this thing"* (animación Minecraft + meta-hook) | [Ver](https://www.tiktok.com/@kaidoxmc1/video/7716153159126682932) |
| **87.1×** | 2,100,000 | 24,100 | 10.1 d | `puffin_ae` | *Minecraft Blender Edit* (también 4.62M en IG Reels hace 9.9 d) | [Ver](https://www.tiktok.com/@puffin_ae/video/7718220364601429278) |
| **67.9×** | 18,400,000 | 271,200 | 915 d | `skytrohd` | *Gus's Day Off* (un día libre del Iron Golem en Blender) | [Ver](https://www.tiktok.com/@skytrohd/video/7382286084018818350) |
| **37.4×** | 834,600 | 22,300 | 0.8 d | `izap187` *(ES)* | *"¿Será el fin del hombre araña?"* (humor Minecraft en español, < 24 h) | [Ver](https://www.tiktok.com/@izap187/video/7721655402156281140) |
| **21.3×** | 1,900,000 | 89,400 | 5.1 d | `jackstarson0` | *vs The Warden Animation Test* (también 3.7M en IG Reels hace 5.1 d) | [Ver](https://www.tiktok.com/@jackstarson0/video/7720057817142414599) |
| **17.0×** | 12,600,000 | 740,700 | 36.6 d | `minecraftice2025` | Animación 3D emocional/musical en Blender (+ 6.2M en otro clip hace 26 d) | [Ver](https://www.tiktok.com/@minecraftice2025/video/7708374942454189326) |

#### Instagram Reels (`score = vistas / días / 1000`)

| Score | Vistas | Edad | Autor | Premisa / Caption | Link |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **7012.0** | 13,155,602 | 1.9 d | `realblunderboy` | *"Bro lets build this"* vs. lo que realmente construimos (expectativa vs. realidad, tag-a-friend) | [Ver](https://www.instagram.com/p/DhKLkAhqEUB/) |
| **3816.7** | 10,519,178 | 2.8 d | `slug5547` | *"We are best minecraft builder!"* (comedia construcción) | [Ver](https://www.instagram.com/p/DhH6g7-p0r5/) |
| **724.2** | 3,699,498 | 5.1 d | `jack_starsonn` | *vs The Warden Animation Test* (animación Minecraft) | [Ver](https://www.instagram.com/p/DhB2iIoBlvt/) |
| **466.9** | 4,626,825 | 9.9 d | `puffinontt` | *Minecraft Blender Edit* (cross-platform hit junto a TikTok) | [Ver](https://www.instagram.com/p/Dg1fjgMByLb/) |
| **105.0** | 461,891 | 4.4 d | `plutohmc` | *"Why Is My Totem Acting Like This?"* (el Tótem de la Inmortalidad se rebela / cobra actitud) | [Ver](https://www.instagram.com/p/DhDrclZuqY8/) |
| **52.3** | 504,726 | 9.7 d | `thepromnerd` | *"We stopped playing. He never stopped waiting."* (el perro/lobo esperando en tu mundo viejo — pura emoción/nostalgia) | [Ver](https://www.instagram.com/p/Dg2JLBdxVMu/) |
| **22.5** | 282,377 | 12.5 d | `dweebdemon` | *"there are twelve doors in this village. he doesn't fit through any of them. a day in the life of an iron golem."* | [Ver](https://www.instagram.com/p/Dguvl7ty7lh/) |

### A. Outliers recientes (últimos 7–60 días) — señal caliente

| Score | Vistas | Mediana canal | Likes % | Edad | Canal | Título / Idea | Formato | Link |
| :---: | :---: | :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| **331.6×** | 356,424 | 1,075 | 1.4 % | 2.9 d | LightTangerine | The Villagers - Wheat Song (Villager News Addon) | Largo (56 s) | [Ver](https://www.youtube.com/watch?v=sxMSlSeBKQA) |
| **37.8×** | 2,861,616 | 75,730 | 3.8 % | 20.7 d | Tried Randomly | Megalovania but every pixel is a redstone lamp | Short | [Ver](https://www.youtube.com/shorts/J4UiIKaTlXw) |
| **29.1×** | 2,202,236 | 75,730 | 2.4 % | 22.7 d | Tried Randomly | Caramelldansen but every pixel is a redstone lamp | Short | [Ver](https://www.youtube.com/shorts/emj1M2yzDS0) |
| **17.5×** | 1,328,760 | 75,940 | 2.4 % | 27.3 d | ST-Mine | Steve VS Bad Villager. Underwater Adventures Pt. 2 | Short (44 s) | [Ver](https://www.youtube.com/shorts/WySjHrU3_QE) |
| **9.7×** | 72,560 | ~7,480 | 2.3 % | 1.8 d | Elytra Man | Villager News 1.1: The Book Roasts You Now | Short | [Ver](https://www.youtube.com/shorts/eL01oDjqxBo) |
| **9.1×** | 233,108 | ~25,600 | 1.5 % | 15.9 d | Gamer YB | 50+ New Things Added in Minecraft Deep Freeze Update | Largo | [Ver](https://www.youtube.com/watch?v=7aH1dtiFVUE) |
| **8.4×** | 351,599 | 41,971 | 3.8 % | 0.9 d | LightTangerine | JOLLY Villager News Addon Voicelines! (1.1 Update) | Short | [Ver](https://www.youtube.com/shorts/F4hmwvfStvM) |
| **6.8×** | 174,256 | 25,798 | 1.0 % | 30.4 d | Yonsega *(ES)* | El pollo recordó su muerte… pero algo no encajaba | Largo | [Ver](https://www.youtube.com/watch?v=vB3_0DnERNM) |
| **5.5×** | 134,907 | 24,711 | 3.8 % | 18.7 d | NNPhuwu | I'm about 5 seconds from eating you (MC animation) | Largo | [Ver](https://www.youtube.com/watch?v=-gsuRpmgunU) |
| **5.5×** | 38,093 | 6,970 | 2.4 % | 13.7 d | Craft Stories | When Your Friend Says 'Trust Me'… | Short | [Ver](https://www.youtube.com/shorts/zGsGDIw0NWI) |
| **4.8×** | 33,223 | 6,970 | 3.0 % | 15.7 d | Craft Stories | When Mom Calls You for Dinner Mid-Diamond | Short | [Ver](https://www.youtube.com/shorts/M7e49XGGJ20) |
| **4.6×** | 3,957,515 | 815,036 | 2.0 % | 13.4 d | Minecraft *(Oficial)* | DEEP FREEZE \| Official Trailer | Largo (65 s) | [Ver](https://www.youtube.com/watch?v=YabFtogn8AU) |
| **3.9×** | 2,257,400 | 571,624 | 4.7 % | 32.2 d | Tatislar *(ES)* | IRROMPIBIDIDEIDAD #humor #animation #minecraft | Short | [Ver](https://www.youtube.com/shorts/3A7pKZivSKg) |
| **3.7×** | 2,973,034 | 805,120 | 2.7 % | 30.4 d | GarrettTheCarrot | "Milk Armor" (0.232 % comentarios) | Largo (123 s) | [Ver](https://www.youtube.com/watch?v=0MS_yfHn_Tk) |
| **3.6×** | 25,427 | 6,970 | 3.6 % | 16.7 d | Craft Stories | When You Hear a Creeper Hiss… | Short | [Ver](https://www.youtube.com/shorts/2vzExFIhemo) |
| **2.9×** | 2,582,797 | 883,067 | 0.5 % | 23.6 d | NotSafe | WAIT WHAT (Minecraft) #7 S5 | Largo | [Ver](https://www.youtube.com/watch?v=OGdOlKORZoA) |
| **2.9×** | 29,071 | 10,131 | 2.0 % | 17.3 d | DOA | Iron Golems have the biggest hearts in Minecraft | Short | [Ver](https://www.youtube.com/shorts/bO_OunFa-fQ) |
| **2.7×** | 4,025,347 | ~1.49 M | 4.1 % | 5.6 d | camman18 | Does It Smelt? | Short (42 s) | [Ver](https://www.youtube.com/shorts/TnovpZ7rhjw) |
| **1.8×** | 2,060,037 | 1,143,857 | 2.1 % | 9.4 d | Minecraft *(Oficial)* | MINECRAFT SOUNDS IN REAL LIFE | Short | [Ver](https://www.youtube.com/shorts/hcQmCCgswlc) |

### B. Outliers estructurales de gigantes de animación (benchmark de formato)

| Score | Vistas | Mediana feed | Likes % | Canal | Título | Duración | Link |
| :---: | :---: | :---: | :---: | :--- | :--- | :---: | :--- |
| **6.02×** | 16,299,051 | 2.71 M | 2.4 % | @ElementAnimation | ONE HEAD PAT CHANGED EVERYTHING! | Short | [Ver](https://www.youtube.com/shorts/t34Efp3wul8) |
| **4.94×** | 47,407,061 | 9.60 M | 1.3 % | @GarrettTheCarrot | The nonchalant challenge | Short | [Ver](https://www.youtube.com/shorts/UhBqArzOyKs) |
| **3.57×** | 9,671,418 | 2.71 M | 3.4 % | @ElementAnimation | HIS DAD CONFESSED SOMETHING EVIL… | Short | [Ver](https://www.youtube.com/shorts/EcBqcmFbNl0) |
| **3.32×** | 8,981,210 | 2.71 M | 3.3 % | @ElementAnimation | THIS VILLAGER BRIEFING WENT HORRIBLY WRONG | 34 s | [Ver](https://www.youtube.com/shorts/XR4hqi72Los) |
| **2.00×** | 19,220,429 | 9.60 M | 2.4 % | @GarrettTheCarrot | pov minecraft players | 33 s | [Ver](https://www.youtube.com/shorts/Z6WRD6tfdGI) |
| **1.92×** | 18,916,563 | 9.87 M | 2.8 % | @alanbecker | How To: Open Doors - An Actual Short | Short | [Ver](https://www.youtube.com/shorts/39BPQh6-ZFI) |
| **1.91×** | 18,295,006 | 9.60 M | 2.8 % | @GarrettTheCarrot | Animating your Minecraft Ideas pt. 16 | Short | [Ver](https://www.youtube.com/shorts/mrNZOCI0kIc) |

---

## 2. Qué replicar y por qué funciona (5 patrones validados)

Aplicando `ig-growth-mckeaveney` (*"roba la estructura, no el video; cómo estructuras el tema importa más que el tema"*) y `mc-explainer/references/topics.md` (*"el tema es algo que todo jugador quiere o reconoce; la mecánica rara es el twist"*):

1. **Premisa "objeto/regla absurda tomada 100 % en serio"** (`GarrettTheCarrot` *Milk Armor* 3.7× + 0.232 % comentarios, `camman18` *Does It Smelt?* 4.02M, `NotSafe` *WAIT WHAT* 2.9×).
   - **Por qué pega:** Arranca con un objeto que todos conocen (leche, horno, valla, cama) y empuja su lógica interna hasta lo absurdo. Además genera avalancha de comentarios pidiendo el siguiente objeto → convierte 1 Short en una **serie repetible**.
2. **Vida secreta / burocracia de los Mobs (Aldeanos e Iron Golem)** (`ElementAnimation` 3.3×–6.0×, ola actual *Villager News 1.1* hasta 331×, `ST-Mine` 17.5×, `DOA` 2.9×, `Yonsega` 6.8×).
   - **Por qué pega:** Los aldeanos y mobs clásicos actuando con lógica humana seria (sindicatos, reuniones, venganzas silenciosas) son el núcleo más rentable de la animación corta de Minecraft. Conecta directo con el universo de tu `test-1.0-mc` (*Mundo al revés*).
3. **Micro-tragedia cotidiana de jugador en escalada** (`GarrettTheCarrot` *pov minecraft players* 19.2M / 33 s, `Craft Stories` 5 outliers seguidos de 3.6×–5.5× en un canal chico, `alanbecker` *How To: Open Doors* 18.9M).
   - **Por qué pega:** Reconocimiento instantáneo en < 1.5 s ("eso me pasó ayer"). Al empujar compartidos ("mándaselo al amigo que siempre dice *confía en mí*"), multiplica el alcance fuera de seguidores.
4. **Trend Jacking de Update Reciente (*Deep Freeze*)** (`Minecraft` oficial 3.96M / 4.64× hace 13 días, `Gamer YB` 9.1×).
   - **Por qué pega:** Ventana de búsqueda y recomendación caliente *ahora mismo* (cuevas de hielo, el mob **Frostbite** que lanza bolas de hielo, pisos resbaladizos). Llegar temprano en clave de comedia 3D captura tráfico que todavía no está saturado.
5. **Comedia física y sonora de Minecraft** (`Minecraft` *SOUNDS IN REAL LIFE* 2.06M, `Tried Randomly` 37.8× / 2.86M, `NotSafe` 2.9×).
   - **Por qué pega:** Sonidos vanilla reconocibles (`tools/mc-assets.ps1`) + timing seco + poses caricaturescas sin cara (`Simple Rig`, cadencia `C2`). Menos dependencia de diálogo y mayor tasa de re-visualización (loop).

> **Qué descartar del scouting (ruido / slop):** mods de terror genéricos (*Verity*, *Belowland* — son gameplays largos, no tu formato), *comic dubs* fandom/shipping, compilaciones de clips de SMP (*DrDonut*, *Unstable SMP*) y remakes de tráilers con copyright (*Avengers Doomsday*).

---

## 3. Cómo replicar en tu canal (Sistema completo)

### A. Reglas de identidad fija (`script-brief` + `test-1.0-mc`)
- **Consistencia 1×10:** mantener la misma firma visual y narrativa durante al menos 10 videos:
  - Short **1080×1920 @ 24 fps**, **30–40 s** (~80–105 palabras en español latino).
  - **Blender 4.5 + Bare Bones + `Simple Rig` sin expresiones faciales + cadencia `C2`** (emoción solo con pose/timing, cámara fluida, sin motion blur).
  - **Narrador externo en tercera persona / pasado** con tono serio de documental o tráiler que contrasta con el absurdo visual (jugador mudo).
  - **Subtítulos:** blancos con contorno oscuro arriba (~430 px) y el remate solo en amarillo más grande (`assets/subtitulos.json`).

### B. Arquitectura obligatoria de retención (`ig-growth-mckeaveney` + `script-structure` + `script-retention`)

| Tramo | Tiempo | Objetivo | Mecánica concreta |
| :--- | :---: | :--- | :--- |
| **1. Hook** | 0–3 s | Plantar **una pregunta** en la cabeza + freno visual sin sonido | Acción rara en el frame 1 (0.5 s) + frase < 12 palabras (`script-hooks`). Nada de intros ni contexto previo. |
| **2. Buildup / Escalada** | 3–24 s | Encadenar preguntas y escalar 3 niveles (simple → raro → absurdo) | Interrupción de patrón cada **5–8 s** (`script-retention`): cambio de plano, corte de música en seco, evidencia visual (`dimaxxing` V2/V3) o giro verbal (*"pero…"*, *"entonces…"*). |
| **3. Payoff** | 24–35 s | Responder la pregunta **al final**, nunca antes | Remate visual que contradice la frase del narrador (sostener 1–2 s para que la imagen hable, `dimaxxing` §4.1). |
| **4. Loop / Cierre** | 35–39 s | Empujar watch time > 100 % o comentarios | Conectar visual/sonoramente con el segundo 0 (como el huevo volando en `test-1.0-mc`) o dejar una micro-pregunta implícita que dispare comentarios (*"¿y si lo probara con…?"*). |

### C. Sistema de Hooks (cruce `ig-growth-mckeaveney` × `script-hooks`)

Para cada episodio elegido, antes de guionizar se generan **10 hooks (<12 palabras)** rotando estos 6–7 ángulos y eligiendo el Top 3 según (a) **pregunta mental que abre** y (b) **lectura instantánea sin sonido**:
1. **Bait / Golpe en 0.5 s:** algo impacta o sale mal antes de explicar nada (*"El primer golpe le pareció un accidente."*).
2. **Premisa imposible / Contraste:** objeto cotidiano + consecuencia absurda (*"Descubrió qué pasa si la leche cura la gravedad."*).
3. **Secreto / Detrás de cámaras:** revelar algo oculto que todo jugador sospechó (*"Esto hacen los aldeanos cuando te alejas 128 bloques."*).
4. **Error / Regla rota:** contradecir una creencia segura (*"Tres bloques de tierra siempre detienen a un Golem. Casi siempre."*).
5. **Alto riesgo visible:** diamantes/Nether/Creeper en el frame 1 (*"Tenía 14 diamantes. Y un amigo dijo: confía en mí."*).
6. **Bucle abierto / Falso rescate:** promesa de calma que claramente va a salir mal (*"Por fin encontró un lugar seguro en Minecraft."*).

### D. Amplificación post-master (`video-variants` + `ig-growth-mckeaveney`)
Cuando un episodio esté aprobado y exportado, preparar **3 variantes Trial Reel** cambiando **una sola palanca por variante**:
- `v2`: texto de hook alternativo (pregunta literal vs. afirmación seca).
- `v3`: apertura fría desde el clímax (0.8 s del remate cortado antes del payoff → rebobinado al inicio).
- `v4`: corte de música/SFX distinto en los primeros 3 s.

---

## 4. Top 6 Ideas de Animación Minecraft Listas para Producir

Ordenadas por **evidencia de outlier + potencial de serie + velocidad de producción en tu stack de Blender (`mc_lib.py` + MCprep)**.

### 1. *La Armadura de Leche* (Recomendada #1 — mayor potencial de serie y comentarios)
- **Outliers base:** `GarrettTheCarrot` (*"Milk Armor"*, 3.7×, 2.97M, **0.232 % comentarios**) + `camman18` (*"Does It Smelt?"*, 4.02M, 4.1 % likes).
- **Formato:** Premisa *What-If* tomada en serio + escalada de 3 pruebas.
- **Hook (0–3 s):** Un jugador se tira un balde de leche en la cabeza bajo la lluvia de flechas con veneno y el veneno desaparece. Voz: *"En Minecraft la leche cura todo. Él quiso probar hasta dónde."* (Texto en pantalla: `LA LECHE CURA TODO`).
- **Pregunta que abre:** ¿Hasta dónde puede romper el juego con leche?
- **Buildup (3–26 s):**
  1. Bebe leche tras comer carne podrida → se le cura el hambre.
  2. Se lanza de un barranco con un balde → bebe en el aire y se le "cura" la gravedad (queda flotando rígido en `C2`).
  3. Se fabrica la armadura de baldes de leche y camina hacia un Creeper silbando.
- **Payoff + Loop (26–38 s):** El Creeper lo toca, chispea blanco… y se le "curan" las ganas de explotar (saca una flor / se sienta tranquilo). El jugador festeja, bebe un último sorbo para celebrar… y se le "cura" estar en Minecraft: desaparece con *pop* y queda el balde vacío cayendo al pasto.
- **Por qué gana:** Abre automáticamente comentarios pidiendo el episodio 2 (*"haz armadura de miel / agua / lava"*).

### 2. *Qué hacen los aldeanos cuando te vas* (Recomendada #2 — secuela directa de `test-1.0-mc`)
- **Outliers base:** `@ElementAnimation` (*Villager Briefing*, 3.32×, 8.98M, 34 s) + ola *Villager News 1.1* (`LightTangerine` 331.6× / 8.4×, `Elytra Man` 9.7×).
- **Formato:** Vida secreta de un mob / burocracia seria (`mc-explainer`).
- **Hook (0–3 s):** Un aldeano mira fijamente una pared sin moverse mientras el jugador sale de la aldea. En cuanto el jugador cruza una línea imaginaria, el aldeano se da vuelta derecho y chasquea los dedos. Voz: *"Nadie sabía qué hacían los aldeanos cuando te alejas cien bloques."*
- **Pregunta que abre:** ¿Qué traman en secreto cuando descargas el chunk?
- **Buildup (3–25 s):**
  1. Un aldeano baja una palanca y una casa de madera se convierte en sala de juntas con pizarrón.
  2. En el pizarrón: `MENDING = 64 ESMERALDAS` y `PALO = 0.5`. Todos asienten serios (*hmm* al unísono).
  3. Practican su "actuación": uno se mete a propósito en un hoyo de 2 bloques y otro finge que no encuentra su cama aunque la tiene al lado.
- **Payoff + Loop (25–37 s):** Suena una campana de alarma: el jugador vuelve por la colina. Pánico silencioso en `C1`, esconden el pizarrón en medio segundo. El jugador entra a la casa; los tres aldeanos están congelados mirando la pared. Uno gira lento: *"hmm"*. En el suelo quedó un papelito con el `64`.
- **Ventaja de producción:** Reutiliza directamente tu aldea Bare Bones, `Simple Rig` y el rig de aldeano de `test-1.0-mc`.

### 3. *Doce puertas y no cabe por ninguna (Un día del Iron Golem)* *(Triple validación: YouTube + TikTok + IG Reels)*
- **Outliers base:** `dweebdemon` (IG Reels, **282K** en 12.5 d: *"there are twelve doors in this village. he doesn't fit through any of them"*) + `skytrohd` (TikTok, **18.4M / 67.9×**: *Gus's Day Off*) + `DOA` (YT Shorts, **2.9×**).
- **Formato:** Vida cotidiana de mob (mezcla emoción seca + remate cómico contra el cliché).
- **Hook (0–3 s):** Plano general del Iron Golem bajo la lluvia frente a una puerta de madera de 2 bloques de alto; intenta asomar el hombro y rebota con ruido metálico. Voz: *"Hay doce puertas en esta aldea. No cabe por ninguna."* (Número concreto + contraste visual instantáneo).
- **Pregunta que abre:** ¿Cómo sobrevive su turno diario alguien que protege una aldea donde no puede ni entrar?
- **Buildup (3–25 s):**
  1. Le regala una amapola a un aldeano bebé, que se mete a su casa y le cierra la puerta en la cara.
  2. Un jugador golpea por error a un aldeano → el Golem entra en modo persecución seria en cámara lenta.
  3. El jugador apila los clásicos **3 bloques de tierra** y le tira una flor burlándose.
- **Payoff + Loop (25–36 s):** Silencio. El Golem mira la flor, mira al piso… **coloca 1 bloque de tierra debajo de sus propios pies** y sube con un golpe seco de tierra. Corte al cielo cuando el jugador sale disparado.

### 4. *Cuando tu amigo dice "confía en mí"* (Máximo potencial de compartidos)
- **Outliers base:** `Craft Stories` (*When Your Friend Says 'Trust Me'…*, 5.5× + 4 outliers seguidos) + `GarrettTheCarrot` (*pov minecraft players*, 19.2M, 33 s).
- **Formato:** Escalada en tríada de micro-tragedias (*Anáfora visual*, `dimaxxing` §3.2).
- **Hook (0–3 s):** Dos jugadores al borde de un barranco. El amigo (casco de oro) señala hacia abajo y hace pulgar arriba. Voz: *"Hay tres frases peligrosas en Minecraft. Las tres empiezan con: confía en mí."*
- **Buildup (3–26 s):**
  1. *"Salta, hay agua."* El jugador cae a toda velocidad… y rebota en **lana azul** (`dimaxxing` V3 revelación).
  2. *"Duerme aquí que ya es tarde."* Coloca la cama en el Nether, se acuesta con calma; corte al amigo poniéndose un escudo detrás de un pilar de obsidiana antes del destello.
  3. *"Pisa esta placa, es mi base secreta."* El jugador duda, mira al amigo, el amigo asiente solemne.
- **Payoff + Loop (26–37 s):** La pisa. Silencio de 1 segundo. Nada explota: se abre una puerta de hierro hermosa con un cofre de diamantes. El jugador suspira aliviado… y al abrir el cofre suena el *tsss* de 40 TNT debajo mientras el amigo ya observa desde una colina con catalejo.

### 5. *10 segundos en la nueva update (Deep Freeze)* (Oportunidad de tendencia caliente — dic 2026)
- **Outliers base:** `@Minecraft` (*DEEP FREEZE Official Trailer*, 4.64×, 3.96M hace 13 días) + `Gamer YB` (*Deep Freeze Update*, 9.1×, 233K).
- **Formato:** Trend Jacking oportuno + comedia física de escalada.
- **Hook (0–3 s):** Un jugador entra con armadura completa de diamante a la nueva cueva azul de *Deep Freeze*. Pone un pie en el hielo… y sale disparado horizontalmente como disco de hockey. Voz: *"Traía armadura de diamante. No duró diez segundos en la nueva actualización."*
- **Buildup (3–26 s):**
  1. Rebota contra estalactitas heladas intentando frenar con la espada.
  2. Se detiene justo frente a un cofre brillante; respira aliviado.
  3. Por detrás asoma un *Frostbite* (nuevo mob del update) cargando una bola de hielo con absoluta calma.
- **Payoff + Loop (26–36 s):** Impacto seco en la nuca (guiño al huevo de `test-1.0-mc`). El jugador queda congelado en pose triunfal dentro de un cubo de hielo transparente, junto a otros tres jugadores congelados que ya servían de decoración de la cueva.
- *(Nota: verificar detalles exactos de la update `Deep Freeze` en fuentes oficiales de Mojang antes de redactar `facts.md`.)*

### 6. *Expediente físico: 3 cosas imposibles que nadie cuestiona* (Fácil en Blender, humor universal)
- **Outliers base:** `@NotSafe` (*WAIT WHAT*, 2.92×, 2.58M) + `@alanbecker` (*How To: Open Doors*, 1.92×, 18.9M).
- **Formato:** Auditoría científica seria vs. lógica rota de Minecraft.
- **Hook (0–3 s):** Un jugador guarda 64 bloques de oro macizo en el bolsillo sin doblar las rodillas. Voz: *"Un jugador de Minecraft puede cargar la Torre Eiffel en el bolsillo. Pero no puede hacer esto."*
- **Buildup (3–24 s):**
  1. Carga un cofre lleno de oro con una mano sin esfuerzo.
  2. Tala el tronco de abajo de un árbol y la copa entera queda flotando en el aire; un pájaro/pollo la mira confundido.
  3. Camina triunfante hacia su casa… y se topa con **una sola valla de madera**.
- **Payoff + Loop (24–36 s):** Intenta saltarla con el oro: choca. Suelta todo el oro, la espada y hasta el casco para pesar menos: vuelve a chocar. Se queda quieto mirando la valla. Un pollo salta sobre la valla con una alfombra encima y se va caminando.

### 7. *El monstruo llegó a la aldea (POV de los aldeanos)* *(NUEVA — Validada en TikTok 178.8× con cuenta de 1,802 seguidores)*
- **Outliers base:** `bellring3d` (TikTok, **322K con solo 1,802 seguidores = 178.8×**, hace 14 días — animación 3D de aldeanos viendo a Steve como una criatura aterradora).
- **Formato:** *Perspectiva falsa* (`ig-growth-mckeaveney` §2) — humor seco tipo documental de terror aplicado a acciones 100 % normales de cualquier jugador.
- **Hook (0–3 s):** Desde la ventana de una casa, dos aldeanos espían aterrorizados a una silueta rígida al borde del río golpeando un árbol a puño limpio hasta que el tronco flota en el aire. Voz (seria): *"Llegó al amanecer. Y rompió un roble con las manos vacías."*
- **Pregunta que abre:** ¿Qué clase de monstruo llegó al pueblo? (El espectador tarda 2 s en darse cuenta de que el "monstruo" es un jugador normal).
- **Buildup (3–25 s):**
  1. Entra a las casas sin tocar, vacía los cofres de pan y se come 4 panes enteros sin masticar mientras mira a la nada.
  2. Se lleva a un vecino en un bote… por tierra seca (guiño directo a `test-1.0-mc`).
  3. Empieza a rodear la aldea con una pared de tierra de 2 bloques de alto.
- **Payoff + Loop (25–37 s):** Los aldeanos se encierran rezando. El "monstruo" abre la puerta, deja **una mesa de herrero** frente al protagonista… la rompe, la vuelve a poner, la rompe otra vez, buscando un libro encantado. El aldeano suspira: *"hmm"*.

### 8. *"No puedes descansar ahora, hay monstruos cerca"* *(NUEVA — Validada en TikTok 276.1× / 2.2M vistas)*
- **Outliers base:** `dreadvenomx_officail` (TikTok, **2.2M vistas con 7,968 seguidores = 276.1×**: *"Bro had ONE simple goal… JUST LET HIM SLEEP"*).
- **Formato:** Micro-tragedia universal en escalada de 3 niveles.
- **Hook (0–3 s):** Un jugador exhausto cae sobre su cama roja. Rebota de pie con sonido seco. Texto mínimo arriba: `HAY MONSTRUOS CERCA`. Voz: *"Solo quería dormir una noche en paz."*
- **Buildup (3–25 s):**
  1. Sale sin armadura con antorcha: limpia un zombi y un esqueleto afuera. Vuelve a la cama → rebota otra vez.
  2. Construye un muro de obsidiana alrededor de la casa y llena todo de antorchas hasta que parece de día. Vuelve a la cama → rebota otra vez.
  3. Tira TNT al patio para aplanar todo a 30 bloques a la redonda. Vuelve a su cama solitaria en el cráter → vuelve a rebotar.
- **Payoff + Loop (25–36 s):** La cámara atraviesa el piso debajo de la cama (corte transversal tipo diorama): a 4 bloques bajo tierra, en un hueco de 1×1, hay **un solo bebé zombi** girando en círculos sin poder salir. Corte seco al jugador amaneciendo con ojeras mientras un Phantom empieza a bajar.

### 9. *El Tótem que renunció* *(NUEVA — Validada en Instagram Reels, 461K en 4.4 días)*
- **Outliers base:** `plutohmc` (IG Reels, **461,891 vistas en 4.4 días**, score 105: *"Why Is My Totem Acting Like This?"*) + `GarrettTheCarrot` (*Milk Armor*, 2.97M).
- **Formato:** Objeto icónico con voluntad propia / comedia de desgaste laboral.
- **Hook (0–3 s):** El jugador salta a un lago de lava con un Tótem en la mano izquierda… pero el Tótem se cruza de brazos (pose rígida) y niega con la cabeza. Voz: *"Su tótem de la inmortalidad ya había trabajado demasiado esa semana."*
- **Buildup (3–25 s):** Montaje rápido de los últimos 3 días: (1) lo salvó de caerse por mirar el inventario; (2) lo salvó de abrazar a un Creeper; (3) lo salvó de poner una cama en el Nether.
- **Payoff + Loop (25–36 s):** De vuelta a la lava en cámara lenta: el jugador le suplica extendiendo la mano. El Tótem saca un papelito de "RENUNCIA", se baja de su mano al borde de piedra y lo saluda con la manita mientras el jugador toca la lava. *(Cierre perfecto para comentarios: "¿qué ítem debería renunciar después?").*

---

## 5. Lote 3 — Nuevos ángulos validados (Nostalgia, "En tu casa" ES, Física Blender y Escala)

Barrido adicional de **187 canales de YouTube** + **TikTok** (`#minecraftstory`, `#minecraftnostalgia`, `#minecraftblender`, `#minecraftespanol`, 2026-12-22):

| Score | Vistas | Seguidores | Edad | Autor | Premisa / Outlier | Link |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **297.1×** | 5,200,000 | 17,500 | 632 d | `parazzit3d` | *Minecraft blender simulation* (física/simulación visual) | [Ver](https://www.tiktok.com/@parazzit3d/video/7487358155995827486) |
| **151.7×** | 1,100,000 | 7,252 | 114 d | `eddiethetenth` | *Minecraft blind spots - C418* (nostalgia pura) | [Ver](https://www.tiktok.com/@eddiethetenth/video/7679655689718861070) |
| **138.6×** | 20,300,000 | 146,500 | 100 d | `squaashii_` | *"Thank you minecraft"* (emoción / despedida) | [Ver](https://www.tiktok.com/@squaashii_/video/7684744632344825121) |
| **109.3×** | 9,400,000 | 86,000 | 644 d | `blendycraft` | *Game Logic vs Real Life* (Minecraft en Blender) | [Ver](https://www.tiktok.com/@blendycraft/video/7483144859289701654) |
| **109.1×** | 730,200 | 6,691 | 14.4 d | `sw_camo` | *"The world was infinite, but the moments were not"* | [Ver](https://www.tiktok.com/@sw_camo/video/7716641910324071702) |
| **90.4×** | 604,600 | 6,691 | 19.3 d | `sw_camo` | *"Nostalgia is proof you lived a life worth living"* | [Ver](https://www.tiktok.com/@sw_camo/video/7714826673404824854) |
| **73.5×** | 2,000,000 | 27,200 | 69 d | `mc_best_game` | *Minecraft, But I Join Size Civilization* (contraste de escala) | [Ver](https://www.tiktok.com/@mc_best_game/video/7696362703182515478) |
| **70.3×** | 155,000 | **2,206** | 8.5 d | `ruyaxhistorias` *(ES)* | *¿Sabías que ya puedes ocultar tu armadura en Minecraft?* | [Ver](https://www.tiktok.com/@ruyaxhistorias/video/7718105161452850433) |
| **56.9×** | 125,600 | **2,206** | 6.3 d | `ruyaxhistorias` *(ES)* | *¿Qué pasaría si un Sniffer viviera en tu casa de Minecraft?* | [Ver](https://www.tiktok.com/@ruyaxhistorias/video/7718115394443087125) |

### 10. *"El mundo era infinito. Los momentos no."* (Nostalgia pura — máximo potencial de guardados y compartidos)
- **Outliers base:** `sw_camo` (**109.1×** / 730K hace 14 d y **90.4×** / 604K hace 19 d) + `squaashii_` (**20.3M / 138.6×**) + `thepromnerd` (IG Reels **504K** hace 9.7 d).
- **Formato:** Emoción silenciosa (la tercera "E" de `ig-growth-mckeaveney`), 30–35 s, sin chistes, 100 % contraste visual en Blender.
- **Hook (0–3 s):** Un lobo sentado solo frente a una puerta de madera cerrada, mirando una mesa de crafteo vieja con una antorcha. Voz (pausada, baja): *"Hace seis años le dijo: ya vuelvo."*
- **Buildup (3–25 s):** Cambian las estaciones/luz alrededor del mismo plano fijo: lluvia, nieve, atardecer, polvo en los cofres, una telaraña en la esquina. El lobo nunca se levanta. El cuenco/chuleta sigue en el piso.
- **Payoff + Loop (25–35 s):** Suena el sonido clásico de *login* / se abre la puerta de madera lentamente. El lobo gira la cabeza de golpe, se levanta y mueve la cola… pero la luz se apaga y vuelve al plano del principio con el lobo sentado (o sí entra un jugador con skin vieja y cierra con *"El mundo seguía siendo infinito. Solo faltaban ellos."*).

### 11. *¿Qué pasaría si un Sniffer (o Enderman) viviera en tu casa?* (Validada **EN ESPAÑOL** 56.9× en cuenta de 2,206 seg.)
- **Outliers base:** `ruyaxhistorias` (TikTok ES, **125K en 6.3 d con 2,206 seguidores = 56.9×**).
- **Formato:** Serie repetible *"¿Qué pasaría si [mob] viviera en tu casa?"* (ideal para rotar Sniffer, Enderman, Creeper, Warden, Ghast).
- **Hook (0–3 s):** Un Enderman alto en medio de una cocina diminuta de Minecraft, agachado para no golpear el techo y cargando un bloque de la pared. Voz: *"Aceptó compartir renta con un Enderman. Duró un día."*
- **Buildup (3–25 s):**
  1. Le quita un bloque al muro para "redecorar" cada vez que el jugador se da la vuelta.
  2. El jugador deja un balde de agua en la regadera: el Enderman chilla, se teletransporta al techo y vuelve a quitar el techo.
  3. El jugador intenta mirarlo a los ojos para reclamarle… y el Enderman empieza a gritar en `C1`.
- **Payoff + Loop (25–36 s):** El jugador se pone una calabaza en la cabeza para poder hablar con él con calma. Corte abierto: toda la casa desapareció bloque por bloque y el Enderman está parado en medio del césped junto a la cama y un solo bloque de tierra que dejó de "pago".

### 12. *Lógica de Minecraft vs. Física Real* (Validada con **9.4M / 109.3×** en Blender)
- **Outliers base:** `blendycraft` (TikTok, **9.4M / 109.3×**) + `parazzit3d` (TikTok, **5.2M / 297.1×**).
- **Formato:** Comparación lado a lado / split visual rápido (3 rondas de 8 s).
- **Hook (0–3 s):** Un bloque de arena y un bloque de piedra flotan juntos; alguien quita el soporte. Voz: *"En Minecraft, la gravedad solo aplica cuando quiere."*
- **Buildup (3–25 s):**
  1. **El balde de agua:** En física real se hace un charco en la roca; en Minecraft detiene una caída de 100 bloques con un píxel azul.
  2. **El horno/cofre:** En la vida real 1,000 toneladas aplastan la casa; en Minecraft caben en una mano sin doblar el codo.
  3. **El yunque vs. la telaraña:** Un yunque de hierro sólido cae sobre una hoja/antorcha… y se rompe la piedra en pedazos con un *pop*.
- **Payoff + Loop (25–36 s):** El jugador se confía de esa física y se tira a un río de 1 bloque de profundidad… pero era **nieve polvo**. Se queda hundido mirando arriba mientras un yunque cae despacio hacia su cara.

### 13. *Captado en cámara: El mob más raro de Minecraft* (Falso documental / Found-footage cómico)
- **Outliers base:** `Ayu Playz` (YT, **646K / 4.2×** y **530K / 3.4×**: *"I Caught the RAREST Minecraft Mobs on CAMERA!"*).
- **Formato:** Estética de cámara de seguridad / documental de naturaleza serio (overlay mínimo de timestamp o recuadro limpio).
- **Hook (0–3 s):** Plano nocturno algo granulado de un bosque. Voz en susurro serio: *"Durante años se dijo que solo existía una probabilidad entre un millón."*
- **Buildup (3–25 s):**
  1. Se escucha ruido entre los arbustos: cámara hace zoom tembloroso y aparece una **oveja rosa** mirando fijo a la lente.
  2. Corte a otro clip: un **bebé zombi en gallina** cruzando una llanura a toda velocidad.
  3. "Evidencia definitiva": una sombra misteriosa caminando con sigilo detrás de una casa…
- **Payoff + Loop (25–36 s):** El jugador enciende una antorcha para capturar la prueba definitiva: no era un mob raro, era un **Wandering Trader** tratando de venderle 1 flor azul por 5 esmeraldas a las 3 de la mañana. Corte seco cuando el jugador le cierra la puerta.

### 14. *Un bloque más grande cada segundo (La aldea gigante)* (Contraste de escala, **73.5× / 2M**)
- **Outliers base:** `mc_best_game` (TikTok, **2.0M / 73.5×**: *Size Civilization*) + regla `dimaxxing` V6 (*two-shot* de escala).
- **Formato:** Escalada visual pura (fácil de hacer escalando el rig `Simple Rig` en Blender).
- **Hook (0–3 s):** Un jugador normal intenta tradear con un aldeano normal, pero cada vez que recibe "no" (un palo por 10 esmeraldas), el jugador crece un poco más. Voz: *"Cada mal trato lo hacía más grande."*
- **Buildup (3–25 s):**
  1. Mal trato #1 → ya golpea el techo de la casa.
  2. Mal trato #2 → ya es del tamaño del Iron Golem, que lo mira nervioso y retrocede un paso.
  3. Mal trato #3 → ya se ve toda la aldea como maqueta bajo sus pies.
- **Payoff + Loop (25–36 s):** El jugador gigante se agacha para señalarle la mesa al aldeano minúsculo. El aldeano suspira (*hmm*), pone **1 esmeralda por 64 palos**… y el jugador vuelve instantáneamente a tamaño normal (o encoge tanto que ahora un pollo gigante lo mira desde arriba, en loop con `test-1.0-mc`).

### 15. *El Creeper con alergia al polvo* (Comedia seca de un solo chiste en escalada)
- **Outliers base:** `Craft Stories` (*Creeper Hiss* 3.6×) + `@alanbecker` (*How To: Open Doors* 1.92× / 18.9M) + `GarrettTheCarrot` (*pov minecraft players* 19.2M).
- **Formato:** Malentendido silencioso (`Simple Rig` + poses `C2` + sonido vanilla `entity.creeper.primed`).
- **Hook (0–3 s):** Un Creeper camina tranquilamente por una casa de madera impecable. Respira hondo, parpadea blanco (*tsss*)… y suelta un estornudo chiquito. Voz: *"No era agresivo. Solo tenía alergia."*
- **Buildup (3–25 s):**
  1. Intenta ayudar a limpiar la casa del jugador, pero cada vez que barre polvo se hincha y brilla blanco.
  2. El jugador entra con espada de diamante; el Creeper levanta las patas suplicando calma, se limpia la nariz con una flor… y la flor le dispara otro *tsss*.
  3. Persecución en cámara lenta donde el jugador solo quiere correr lejos y el Creeper solo quiere un pañuelo.
- **Payoff + Loop (25–36 s):** El jugador le lanza un balde de leche (guiño a idea #1). El Creeper se calma, suspira feliz, da un paso atrás… y pisa un cactus. *Tsss*. Corte seco a la pantalla en blanco justo en el destello.

---

## 6. Siguiente paso recomendado

Ahora tienes **15 ideas validadas por outliers reales** (YouTube + TikTok + Instagram Reels) repartidas en 4 pilares:
- **Humor absurdo / viral de comentarios:** #1 *Armadura de Leche*, #9 *El Tótem que renunció*, #11 *Un Enderman en tu casa* (validada EN ESPAÑOL).
- **Vida secreta / POV de mobs (secuela de `test-1.0-mc`):** #2 *Qué hacen los aldeanos*, #3 *Doce puertas (Iron Golem)*, #7 *El monstruo llegó a la aldea (POV aldeanos)*.
- **Micro-tragedias / física / escala:** #4 *"Confía en mí"*, #8 *"Hay monstruos cerca"*, #12 *Física real vs. Minecraft*, #14 *Un bloque más grande*.
- **Emoción / nostalgia (mayor tasa de guardados):** #10 *"El mundo era infinito. Los momentos no."*

Elige 1 para pasar a Etapa 1–2 del `WORKFLOW.md` (`brief.md`, 10 hooks, guion con `humanizer`, voz guía y storyboard escrito).
