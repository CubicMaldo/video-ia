# Análisis de referencia: `@skitlessq` (SkitlessQ)

> **Origen:** `https://www.instagram.com/skitlessq/` (31 Reels · 28.9K seguidores · también `youtube.com/@SkitlessQ`, `tiktok.com/@skitlessq`)
> **Fecha de captura:** 2026-12-23
> **Enfoque de la referencia:** Animación 3D corta de Minecraft (11–59 s), actuación con **ojos 2D planos sin boca**, puesta en escena cinematográfica/cómica, ganchos de texto pixel en tercio superior (incluyendo cuenta regresiva viva) y ritmo de remate en seco para Reels/Shorts.
> **Método:** Inspección del perfil y descarga local de 5 Reels representativos con `yt-dlp`, medición con `ffprobe`/`ffmpeg` (loudness EBU R128, cortes `scene > 0.22`, contact sheets) y revisión audiovisual directa (frames + audio) en Antigravity. Los archivos multimedia locales viven en `references/skitlessq/` (en `.gitignore`).

## 1. Muestra analizada y ficha técnica

| ID / Reel | Título / Tema | Vistas | Formato | Duración | Cortes (`>0.22`) | Loudness (`LUFS` / `LRA`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [`DfNTwTvRf1C`](https://www.instagram.com/reel/DfNTwTvRf1C/) | *My brother* (aliarse con un zombi contra un esqueleto) | 3.2M | `720×1280` (9:16), 30 fps | `11.7 s` | 4 | `-14.5 LUFS` · `3.9 LU` |
| [`Dd9QKeqzhhI`](https://www.instagram.com/reel/Dd9QKeqzhhI/) | *There is no eternal peace* (The Sift en 2b2t, cuenta regresiva) | 2.2M | `720×1280` (9:16), 30 fps | `16.8 s` | 5 | `-14.2 LUFS` · `3.3 LU` |
| [`DeUmXt4zBGv`](https://www.instagram.com/reel/DeUmXt4zBGv/) | *On your feet, Steve* (parodia AoT + End Poem / Herobrine) | 1.7M | `720×1280` (9:16), 30 fps | `23.5 s` | 11 | `-14.3 LUFS` · `8.7 LU` |
| [`Dc3wHsTz-i5`](https://www.instagram.com/reel/Dc3wHsTz-i5/) | *Herobrine's Flame Arrow* (acción JJK vs Blaze) | 1.6M | `1280×720` (16:9), 30 fps | `59.4 s` | 21 | `-14.2 LUFS` · `3.9 LU` |
| [`DgdPB6kROBC`](https://www.instagram.com/reel/DgdPB6kROBC/) | *Switch Up* (Piglin en el Nether + audio GTA SA) | 1.0M | `720×1280` (9:16), 30 fps | `13.8 s` | 8 | `-14.1 LUFS` · `4.8 LU` |
| [`DhTYh1dxeF2`](https://www.instagram.com/reel/DhTYh1dxeF2/) | *Useless 1v1* (combate fluido + nube 2.5D pixelada, último video) | 27.7K *(recién subido)* | `720×1280` (9:16), 30 fps | `15.0 s` | — | 30 fps fluido + *holds* selectivos |

**Resumen técnico:**
- **Loudness muy consistente:** `-14.1` a `-14.5 LUFS`, comprimido (`LRA 3.3–4.8 LU` en comedia/acción; `8.7 LU` en drama/tensión).
- **Duración óptima de skit cómico:** `11–17 s` con `4–8` cortes (plano medio de `1.7–3.3 s`). Sin intro, sin despedida, corte en seco justo en el remate (fomenta *loop* inmediato).
- **Formato principal:** `9:16` vertical para skits de humor; `16:9` widescreen reservado para secuencias de combate estilo anime (`Dc3wHsTz-i5`).

## 2. Rigging, actuación y caras 2D (compatible con `mc_faces` / `AGENTS.md` #3)

1. **Cuerpo en bloque, cero malla facial 3D:** los personajes mantienen geometría rígida de Minecraft y **boca fija/ausente**. Toda la interpretación recae en:
   - **Ojos 2D planos muy expresivos:** pupilas que se agrandan en pánico (`DgdPB6kROBC 0:03`), ojos entrecerrados en calma o satisfacción (`DgdPB6kROBC 0:00`, `Dd9QKeqzhhI 0:13`), mirada de reojo cómplice (`DfNTwTvRf1C 0:04`), cambio súbito a ojos blancos brillantes tipo Herobrine (`DeUmXt4zBGv`).
   - **Lenguaje corporal claro por silueta:** inclinación de cabeza para duda, manos en alto al rendirse/pedir calma (`DgdPB6kROBC 0:05`), tirarse de espaldas en cruz al pasto (`Dd9QKeqzhhI 0:13`), pose heroica en contrapicado (`DfNTwTvRf1C 0:01–0:03`).
2. **Avatar reconocible como marca:** skin propia (traje negro, camisa blanca y corbata azul con ojos blancos luminosos) presente en casi todos los skits cómicos junto a mobs vanilla (zombi, esqueleto, piglin) o Steve/Herobrine.

## 3. Dirección de cámara, luz y VFX 3D

- **Contrapicado épico para chistes cotidianos (`low-angle`):** en `DfNTwTvRf1C`, el jugador y el zombi caminan hacia cámara desde abajo como si fueran héroes de película solo porque un esqueleto falló una flecha. El contraste entre cámara solemne y situación trivial es el motor visual del gag.
- **Plano-contraplano rápido en careos (`DgdPB6kROBC`):**
  - `0:00` entrada relajada → `0:01–0:02` Piglin saltando y apuntando con ballesta → `0:03` primer plano cerrado de ojos en pánico → `0:05` plano general mientras se equipa el casco de oro → `0:07–0:08` zoom lento al Piglin bajando el arma → `0:10–0:13` cambio brusco de ánimo y choque de manos.
- **Impact flash blanco a pantalla completa:** usado en el choque de manos (`DfNTwTvRf1C 0:07`) y en la explosión final (`Dd9QKeqzhhI 0:16`). Da sensación de impacto masivo sin recargar la animación.
- **Atmósfera por color de niebla y luz:** cada skit tiene una paleta dominante clara y separada del fondo:
  - Azul nocturno frío (`DfNTwTvRf1C`),
  - Cian/verde pastel luminoso para falsa paz antes del caos (`Dd9QKeqzhhI`, `DeUmXt4zBGv`),
  - Rojo/dorado cálido del Nether con lava emisiva (`DgdPB6kROBC`),
  - Alto contraste rojo oscuro / naranja fuego en acción anime (`Dc3wHsTz-i5`).
- **VFX voxelizados / 2.5D con deformación de bordes pixelados:**
  - En los últimos videos (`DhTYh1dxeF2` `0:11`, `Dd9QKeqzhhI` `0:15–0:16`), las explosiones y nubes de impacto son **2.5D estilizadas** (nubes/ondas con contorno duro recortado, nunca humo fotorrealista).
  - **Efecto clave a adoptar (explosión 2.5D + distorsión pixelada de bordes):** cuando hay una explosión detrás o alrededor de un modelo, la explosión funciona en plano 2.5D y **deforma visualmente los modelos que están enfrente**, rompiendo sus bordes en **píxeles/bloques** (onda de calor + destello).
  - **Receta en Blender 4.5 (Compositor + 3D):**
    1. Renderizar la explosión/humo 2.5D (plano orientado a cámara o sprites voxelizados sin blur) en un *View Layer* o máscara separada, con *impact flash* blanco/amarillo de 2–3 cuadros.
    2. Detectar el contorno de los modelos que están delante de la explosión (máscara de profundidad Z / Cryptomatte del personaje + `Dilate/Erode` para aislar la franja de borde).
    3. Sobre esa franja de borde dentro de la zona de la explosión, aplicar **pixelación en bloque** (`Scale` abajo → `Scale` arriba en modo `Nearest`) + **`Displace`** con ruido cuantizado en bloques animado cuadro a cuadro. El interior del personaje se mantiene legible, mientras la silueta frente al estallido se pixela y vibra con la onda expansiva.
- **Cadencia fluida con toque *choppy* curado (30 fps):**
  - En sus últimos videos (`DhTYh1dxeF2`), la base corre a **30 fps** y **no es rígidamente choppy todo el tiempo**: usa animación fluida (`C1`, 30 poses/s) en ataques, caídas, carreras, cámara dinámica y golpes rápidos, y aplica *holds* selectivos (`C2`, 15 poses/s) solo en poses de actitud, anticipación y remates. Esto evita que se vea trabado y guía nuestra calibración en [cadencia-variable.md](cadencia-variable.md).

## 4. Fórmula de gancho (Hook) y tipografía

1. **Texto superior fijo sin caja (`top-centered meme caption`):**
   - Fuente pixel estilo Minecraft, blanca con sombra/contorno oscuro duro, **sin recuadro de fondo**, `2–3` líneas centradas en el tercio superior (dejando libre el tercio medio para los rostros y el inferior para la UI de Reels/Shorts).
   - Plantillas recurrentes:
     - *"How it feels [situación ultra específica de jugador]..."* (`DfNTwTvRf1C`, 3.2M)
     - *"[Mob] when you [error común en Minecraft]"* (`DgdPB6kROBC`, 1.0M)
     - *"What [jugador] feel to [premisa] just for it to be [giro] X seconds later"* (`Dd9QKeqzhhI`, 2.2M)
2. **Cuenta regresiva viva integrada en el hook (`Dd9QKeqzhhI`):** el número `16 seconds later` desciende segundo a segundo (`16 → 15 → ... → 1 → 0`) sincronizado con el estallido final. Retiene hasta el último frame sin añadir widgets extra.
3. **Bocadillos / texto en escena solo cuando aporta al formato:**
   - En `DeUmXt4zBGv`, usa texto diegético flotante del End Poem + globos pixel blancos con borde negro (`YOU ARE THE PLAYER`, `WAKE`, `UP`) en el clímax.
   - En `Dc3wHsTz-i5` (16:9 anime), subtítulos pequeños abajo con fondo oscuro translúcido.
   - Cero HUD vanilla recargado en los skits.

## 5. Audio y comedia

- **Recontextualización de audio icónico:** los skits cómicos no usan narrador propio; toman una escena de audio reconocible (GTA San Andreas *"You picked the wrong house, fool"* en `DgdPB6kROBC`, música heroica de entrada en `DfNTwTvRf1C`, monólogo sereno en `Dd9QKeqzhhI`) y la traducen literalmente a una mecánica de Minecraft (armadura de oro con Piglins, flecha perdida de esqueleto, destrucción en 2b2t).
- **Giro brusco en el 35–45 % o en el último segundo:**
  - *Switch-up* a mitad del clip (`DgdPB6kROBC`: amenaza → se pone casco de oro → amistad inmediata).
  - *Payoff* explosivo en el último segundo (`Dd9QKeqzhhI`: calma absoluta con música emotiva → explosión blanca al llegar a `0`).
- **Nota de derechos:** para nuestro canal en YouTube (especialmente largo o monetizado), **no copiar** diálogos/OST con derechos de autor; replicar la **estructura de contraste y timing** usando voz propia, SFX de Minecraft (`tools/mc-assets.ps1`) y música libre/licenciada.

## 6. Reglas reutilizables para `minecraft-video-suite`

1. **Ojos 2D como motor de acting (`mc_faces`):** priorizar 4 estados limpios (normal, pánico/ojos abiertos, calma/ojos cerrados, sospecha/reojo) antes de complicar poses de cuerpo.
2. **Skits/Shorts de 12–18 s sin narrador:** probar el formato *caption superior pixel (2–3 líneas) + acción 3D inmediata + corte seco en el remate*.
3. **Cuenta regresiva dentro del hook:** cuando el remate sea un desastre o giro inevitable, poner el contador vivo dentro de la propia frase superior (`...en 12 segundos`).
4. **Impact flash blanco (2–4 frames):** recurso rápido y fiel al lenguaje Minecraft para rematar choques de manos, impactos o explosiones.
5. **Contrapicado + plano-contraplano limpio (`mc_moves`):** alternar cámara heroica exagerada con primeros planos cortos de reacción para comedia visual sin recargar de motion graphics.
6. **Referencia directa de mundo (`the-sift`):** `Dd9QKeqzhhI` complementa los frames en [the-sift/](the-sift/) con puesta en escena vertical y transición calma → explosión.
7. **Explosiones 2.5D con deformación pixelada de bordes:** aplicar el efecto de onda 2.5D que pixela/deforma los bordes de los modelos situados enfrente de la explosión (sección 3 y `docs/PIEZAS.md`).
8. **Fluidez a 30 fps (`C1` en acción, `C2` selectivo):** subir el proyecto a `30 fps` y reservar `C2` para poses/remates, dejando la acción rápida en `C1` para evitar la sensación de animación demasiado *choppy*.
