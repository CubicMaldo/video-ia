# Cadencia variable — Lenguaje de movimiento (*Spider-Verse*, *The Lego Movie* y *The Lego Batman Movie*)

> **Qué es:** la norma de animación de personajes, mobs y objetos protagonistas de la suite. Complementa la paleta, el acabado y el ritmo de [mc-animation-patterns.md](mc-animation-patterns.md) y [mc-style-speedsilver](../.agents/skills/mc-style-speedsilver/SKILL.md); no los reemplaza.
> **Actualizado:** 2026-12-23 (calibración de fluidez a **30 fps** con referencia `@skitlessq`). Fuentes en la sección 9. Las recetas de la sección 6 se probaron en las herramientas instaladas.

## 1. La idea

El video corre siempre a los mismos FPS. Lo que cambia es **cuántas poses nuevas por segundo recibe cada entidad**, y ese número depende de lo que siente o de lo que le pasa.

Un creeper asustado cambia de pose 10 veces por segundo mientras la cámara se desliza a 30. Cuando toma confianza, sus poses suben a 15 y después a 30. El espectador no lo nombra, pero lo percibe: primero torpe, luego seguro.

El resultado buscado es **entrecortado y fluido a la vez**. Son dos cualidades que salen de sitios distintos:

| Cualidad | De dónde sale |
| :--- | :--- |
| Entrecortado | Cada pose se sostiene 2, 3 o más fotogramas, sin intermedios ni *motion blur* |
| Fluido | Poses bien elegidas, arcos limpios, espaciado con aceleración y una cámara que se mueve en todos los fotogramas |

Si faltan los arcos y el espaciado, bajar la cadencia solo produce una animación que parece trabada.

**No es:** bajar los FPS del export, aplicar un efecto a todo el cuadro, perder fotogramas por un render lento ni hacer cámara lenta. La acción dura lo mismo con cualquier cadencia.

## 2. Vocabulario

| Término | Significado |
| :--- | :--- |
| **FPS del proyecto** | Fotogramas del archivo final: **30 fps por defecto** (o 60). No bajar a 24 fps: a 24, `C2` cae a 12 poses/s y se percibe demasiado *choppy* |
| **Hold** | Fotogramas que dura una pose antes de cambiar |
| **En unos, doses, treses…** | Hold de 1, 2, 3… fotogramas. Viene de la animación a mano, sobre 24 fps |
| **Cadencia** | Poses nuevas por segundo: FPS del proyecto ÷ hold |

### Niveles del sistema (calibración fluida 30 fps — Spider-Verse + `@skitlessq`)

La suite trabaja a **30 fps** (o 60). Usa los niveles `C`, no los números de hold sueltos, para que el efecto se vea igual en ambos. **Regla de fluidez:** mantener el sello *snappy* sin caer en rigidez excesiva — usar **`C1` (30 poses/s)** en acción rápida, desplazamientos, golpes, esquives y acercamientos, y **`C2` (15 poses/s)** en poses contenidas, actuación y remates cómicos.

| Nivel | Hold a 30 fps | Hold a 60 fps | Poses/s | Equivalente en cine (24 fps) | Sensación y uso |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **`C1` (acción/fluido)** | **1** | **2** | **30** | unos (24/s) | Fluido y curado: combate, carreras, saltos, esquives, golpes, giros rápidos, acercamientos a cámara |
| **`C2` (base expresiva)** | **2** | **4** | **15** | doses (12/s) | Toque *choppy* controlado: poses claras, diálogo/actuación, anticipación, remates cómicos |
| `C3` *(uso breve)* | 3 | 6 | 10 | treses (8/s) | Torpe, nervioso o duda puntual (**máx. ~0,8 s** seguidos; evitar tramos largos que se sientan trabados) |
| `C4` *(uso breve)* | 4 | 8 | 7,5 | cuatros (6/s) | Pesado, amenazante (mobs colosales tipo Warden/Golem en pisada o carga) |
| `C6` *(impacto)* | 6 | 12 | 5 | seises (4/s) | Golpe, shock, *impact frame*. Solo 1–2 poses breves |

## 3. Qué hicieron en las películas

### *Spider-Man: Into the Spider-Verse* y *Across the Spider-Verse*

Aportan la **cadencia expresiva**, el contraste entre personajes/partes del cuerpo y los *smears* limpios sin *motion blur*.

| Hecho | Solidez |
| :--- | :--- |
| *Into the Spider-Verse* se animó casi por completo en doses, como herramienta de estilo. El efecto buscado: todo se siente más nítido y las poses se leen mejor (Josh Beveridge, jefe de animación de personajes) [1][2] | Equipo |
| La cadencia podía variar dentro de un personaje: la cara en unos y el cuerpo en doses [1] | Equipo, parafraseado por *Variety* |
| No usaron *motion blur*. Lo sustituyó un eco nítido de la imagen (Geeta Basantani, iluminación y composición) [3] | Equipo |
| Los *smears* y líneas de tinta funcionan uno o quizá dos fotogramas, no más (criterio de Beveridge) [3] | Equipo |
| Pelo y tela se simulan en unos; de lo contrario, la simulación salta (Jeff Panko, supervisor de animación) [3] | Equipo |
| Las poses en doses parpadeaban (*strobing*) al combinarse con el movimiento de cámara, y necesitaron herramientas propias para evitarlo [1] | Equipo |
| Hobie, en la secuela *Across the Spider-Verse*: chaqueta en cuatros, cuerpo en treses, partes en doses y guitarra a veces en seises (Alan Hawkins, jefe de animación de personajes) [4] | Equipo |
| Miles empieza en doses junto a un Peter en unos, y pasa a unos cuando gana confianza [5][6] | Lectura muy extendida de comentaristas. No encontramos una cita del equipo que la confirme |

### *The Lego Movie* (2014) y *The Lego Batman Movie* (2017)

Aportan el **criterio de cuerpo rígido**: cómo lograr un movimiento lleno de vida sin *squash and stretch* ni deformación orgánica, igual que el `Simple Rig` de Minecraft.

| Hecho | Solidez |
| :--- | :--- |
| En *The Lego Movie* animaron en doses y treses para imitar el *stop-motion* físico y respetar las limitaciones reales del juguete: sin *squash and stretch* ni dobleces imposibles en brazos o piernas (Phil Lord, Chris McKay y Rob Coleman) [7] | Equipo |
| Evitaron el *motion blur* CGI estándar y lo sustituyeron por ***brick blur***: una tira o estela de piezas con los colores del personaje que sugiere la velocidad sin romper la estética de bloques (Aidan Sarsfield, supervisor de CG) [8] | Equipo |
| En *The Lego Batman Movie* usaron piezas negras y amarillas detrás de Batman como *brick blur* en lugar de desenfoque tradicional o *smears* dibujados [9] | Equipo / cobertura técnica |
| En *The Lego Batman Movie* mezclaron cadencias según la parte y la velocidad: cuerpos en cuatros o seises con bocas en doses, y paso a unos en secuencias de acción muy rápidas donde los holds largos resultaban bruscos [9] | Equipo / cobertura técnica |
| En lugar de deformar mallas rígidas, aplicaron ***replacement animation*** (sustitución de piezas): cambiar una capucha/expresión por otra o reemplazar un brazo/prop por uno distinto en el fotograma siguiente [10] | Equipo / cobertura técnica |
| Aunque mantuvieron los personajes rígidos sin *motion blur*, reintrodujeron desenfoque parcial selectivo en agua, salpicaduras y ciertos paneos rápidos para que no vibraran ni perdieran lectura [10] | Equipo / cobertura técnica |
| Todos los efectos visuales (agua, humo, fuego, explosiones) se construyeron con piezas del propio mundo para sostener la ilusión física [7][8][10] | Equipo |

**Qué tomamos de cada una:** *Spider-Verse* guía cuándo y por qué cambia la cadencia (sección 4). *The Lego Movie* y *The Lego Batman Movie* guían cómo se mueve un cuerpo **rígido y modular** sin deformarlo: holds en `C2`/`C3`/`C4`, *replacement* de piezas, *brick blur* con cubos y VFX del mismo lenguaje de bloques.

**Qué es nuestro:** la tabla de emociones de la sección 4 es una regla de esta suite. Amplía la lectura de Miles, el caso de Hobie y la mezcla de cadencias de *Lego Batman*; no es una tabla de ningún estudio.

## 4. La emoción y la velocidad deciden la cadencia

A **30 fps**, alterna con criterio entre **`C2` (15 poses/s)** para poses/actuación y **`C1` (30 poses/s)** para cualquier movimiento rápido o fluido (como hace `@skitlessq` en sus últimos videos y *The Lego Batman Movie* en acción). No fuerces `C2` ni `C3` en acciones largas donde se pierda fluidez.

| Estado o momento | Cadencia | Cómo se anima | Ejemplo en Minecraft |
| :--- | :--- | :--- | :--- |
| Normal, actuación, poses | `C2` (a 30 fps) | Poses claras, cabeza que se adelanta al cuerpo; suave y nítido | Jugador que se asoma o reacciona |
| Acción rápida, carrera, combate, esquive | `C1` | Arcos amplios y continuos; fluidez curada | 1v1, esquive, salto, caída, acercamiento a cámara |
| Inseguro, duda breve | `C3` *(breve)* → `C2` | Anticipación corta (< 0,8 s) antes de pasar a `C2`/`C1` | Duda antes de abrir una puerta o saltar |
| Gana confianza | `C2 → C1` | El salto a `C1` coincide con el logro visible | El mismo salto fallado y luego clavado |
| Enojo, ataque | `C2` en carga, golpe en `C6` (1–2 poses), descarga en `C1` | Pose extrema sostenida y descarga fluida | Golpe crítico con espada o maza |
| Peso, amenaza | `C4` *(breve)* o `C2` | Pocas poses muy separadas; suelo y cámara en `C1` | Warden, Ravager, Golem |
| Sobrenatural, *glitch* | Cuerpo `C2`/`C3`, parte alterada `C6` | Las partes cambian en fotogramas distintos | Enderman antes de teletransportarse |
| Shock, revelación | `C6`, 1 o 2 poses | Silueta congelada; cámara y partículas siguen | Ver el `0` en el contador de tótems |
| Tristeza, agotamiento | `C2` con poca amplitud (o `C3` muy breve) | Caídas lentas sin que se sienta trabado | Perder el mundo hardcore |
| Cámara lenta | `C1` | Fluido sobre el tiempo final | Clímax |

### Cómo cambiar de nivel

1. **En un acento:** contacto, golpe, parpadeo de luz, palabra clave o corte. Nunca a mitad de un arco.
2. **Un nivel por vez** en los arcos emocionales. Saltar varios queda reservado al impacto y al shock.
3. **Mínimo 0,4 s por nivel**, salvo el impacto. Cambios más cortos se leen como error de render.
4. **El contraste cuenta la historia.** Si todos los personajes están en `C3`, nadie parece inseguro.
5. **La duración no cambia.** Se modifican las poses mostradas, no el tiempo de la acción ni la sincronía con la voz.

## 5. Quién lleva cadencia y quién no

| Elemento | Cadencia |
| :--- | :--- |
| Cámara | Siempre todos los fotogramas del proyecto |
| Personaje o mob protagonista | Según la emoción, `C2` por defecto |
| Accesorios (capa, arma, ítem en mano) | Igual que el cuerpo, o un nivel más lento si el personaje es caótico |
| Mobs de fondo | `C2` constante, sin competir con el protagonista |
| Mundo, cielo, agua, luz | Todos los fotogramas |
| Partículas, fluidos y bloques que caen | Todos los fotogramas (como en *Lego Batman*, para que no vibren); `C2` si son dibujo 2D o sprites hechos a mano |
| Sprites protagonistas en HUD | `C2` en la entrada y en el gesto; un nivel distinto si el beat lo pide |
| Texto, cifras, barras, mapas y paneles | Todos los fotogramas. La lectura manda |

Máximo **tres cadencias visibles a la vez**, sin contar la cámara, y **una sola entidad** con cadencia expresiva por plano, salvo que la escena trate del contraste entre dos.

### Keyframing

- **Pose a pose.** Primero anticipación, contacto, extremo y asentamiento; cada pose debe leerse como silueta. El `Simple Rig` no tiene cara, así que la pose carga toda la emoción.
- **Diseña arcos y espaciado en unos** y aplica la cadencia al final. Ajusta los keyframes para que los extremos caigan en un fotograma que se muestra.
- **Espaciado desigual.** Separa mucho las poses en la parte rápida y júntalas al llegar. Un espaciado uniforme convierte el hold en trabado.
- **Cuerpo rígido, sin *squash & stretch* orgánico.** Al estilo de *The Lego Movie*, no dobles ni comprimas extremidades del `Simple Rig` como goma. Vende la fuerza con la pose, la anticipación y el tiempo de hold. Cuando una acción o expresión necesite una forma que el rig no tiene, usa **sustitución de pieza** (*replacement*): cambia el ítem, la textura o una variante rígida en el fotograma de contacto.
- **Sin *motion blur* en entidades con cadencia.** Para un movimiento muy rápido, usa un ***brick blur*** / *smear* de 1 o 2 fotogramas con lenguaje de bloques (criterio de *The Lego Movie* y *Lego Batman*): estela corta de cubos o píxeles con los colores del personaje, extremidad reemplazada por una tira rígida o copia dura de la pose anterior.
- **VFX del propio mundo.** Siempre que la toma lo permita, humo, chispas, salpicaduras y explosiones usan cubos o partículas pixeladas de Minecraft en lugar de simulaciones realistas ajenas al estilo.
- **Holds vivos.** En una pausa de más de 0,5 s, conserva una deriva mínima en la misma cadencia. El shock es la excepción.

### Dos fallos que hay que prevenir

- **Pies que patinan.** Si el cuerpo avanza en unos y las piernas cambian en doses, el pie resbala. Con contacto en el suelo, desplazamiento y pose llevan la misma cadencia y el mismo inicio.
- **Parpadeo con cámara de seguimiento.** Si la cámara avanza en unos y el personaje en doses, el personaje vibra dentro del cuadro. En vuelo o caída, pasa solo su desplazamiento general a unos y deja las poses en su cadencia. En el suelo, suaviza o reduce el seguimiento, o sube el personaje a `C1` en ese tramo.

## 6. Recetas por herramienta

Haz que la duración de cada tramo sea múltiplo de su hold. Así el cambio de nivel no corta una pose.

### Blender 4.5

Modificador `Stepped` sobre las curvas. No es destructivo: se puede quitar o cambiar sin rehacer los keyframes. Haz backup del `.blend` antes.

```python
import bpy

def set_cadence(action, segments, bones=None):
    for fc in action.fcurves:
        if bones and not any(f'"{b}"' in fc.data_path for b in bones):
            continue
        for m in [m for m in fc.modifiers if m.type == "STEPPED"]:
            fc.modifiers.remove(m)
        for start, end, hold in segments:
            if hold < 2:
                continue
            m = fc.modifiers.new("STEPPED")
            m.frame_step, m.frame_offset = hold, start
            m.use_frame_start = m.use_frame_end = True
            m.frame_end = end
            m.frame_start = start

set_cadence(bpy.data.objects["Steve"].animation_data.action, [(1, 25, 3), (25, 49, 2), (49, 73, 1)])
```

- Asigna `frame_end` antes que `frame_start`. Al revés, Blender 4.5 ignora el inicio y el tramo altera los fotogramas anteriores.
- `bones=["Arm.R"]` da otra cadencia a una parte, como la guitarra de Hobie.
- Si dos personajes comparten acción, duplícala antes.
- Simula tela, pelo y físicas con la animación en unos; aplica la cadencia después y no vuelvas a simular.
- Desactiva el *motion blur* del render. Nunca uses `Frame Step` de la escena: también saltaría la cámara.

### HyperFrames (GSAP)

Las poses van en un timeline propio en pausa y el principal lo recorre por escalones. Texto y cámara se quedan en el principal.

```js
const FPS = 30;
const hold = n => p => Math.floor(p * n + 1e-6) / n;
const cadence = (tl, pose, segments) => segments.forEach(([a, b, h]) =>
  tl.fromTo(pose, { time: a },
    { time: b, duration: b - a, ease: hold(Math.round((b - a) * FPS / h)), immediateRender: false }, a));

const pose = gsap.timeline({ paused: true });
cadence(tl, pose, [[0, 0.8, 4], [0.8, 1.4, 2], [1.4, 2, 1]]);
```

Los tiempos de `segments` coinciden en ambos timelines. No uses `steps(n)` de GSAP: reparte el tramo en `n + 1` mesetas y los holds salen desiguales.

### EffectCraft

Cadencia fija en toda la capa: efecto `Posterize Time` con `Frame Rate` 15 (`C2`), 10 (`C3`), 7,5 (`C4`) o 5 (`C6`). Aplícalo a la precomposición de la entidad, no a una capa de ajuste sobre todo el cuadro.

Cadencia por tramos: esta expresión en cada propiedad animada (`Position`, `Rotation`, `Scale`). Cada tramo es `[inicio, fin, hold]` y la composición va a 30 fps.

```js
segs=[[0,.8,4],[.8,1.4,2]];t=time;
for(i=0;i<segs.length;i++){s=segs[i];
  if(time>=s[0]-1e-4&&time<s[1]-1e-4){h=s[2]*thisComp.frameDuration;t=s[0]+Math.floor((time-s[0])/h+1e-4)*h;}}
valueAtTime(t)
```

### FilmCraft

- La cadencia llega ya hecha en cada clip. No la añadas sobre el montaje: escalonaría también la cámara.
- Desactiva *Frame Blending* y *Optical Flow* en estos clips. Ambos inventan fotogramas intermedios y borran el efecto.
- En un *speed ramp*, ralentizar un clip ya escalonado alarga los holds. Vuelve a renderizar la toma con la cadencia calculada sobre el tiempo final.

### Minecraft real (Flashback, `mc-explainer`)

La captura contiene cámara y entidades en una sola imagen, así que **no permite cadencia por personaje**. Úsala a velocidad nativa como mundo y contexto. Los momentos con actuación expresiva se hacen en Blender o como sprite. Un plano capturado solo admite `Posterize Time` completo si la cámara está fija y no hay HUD.

## 7. Cómo se documenta en el storyboard

Cada cuadro con un personaje añade una línea de cadencia con el motivo:

```text
Cuadro 3 · 0:04,0–0:06,4 · Creeper protege el pastel
Cadencia: cuerpo C3 (miedo) → C6 en 0:05,2 al oír el paso (shock, 2 poses) → C2 (decide quedarse)
Cámara: acercamiento lento, continua
```

Si no se puede escribir el motivo entre paréntesis, se queda en `C2`.

**Ejemplo de arco, 6 s a 30 fps: el salto**

| Tiempo | Acción | Cadencia | Fotogramas |
| :--- | :--- | :--- | :--- |
| 0,0–2,0 s | Se asoma al borde, duda, retrocede | `C3` | 60, 20 poses |
| 2,0–3,6 s | Respira, toma carrera | `C2` | 48, 24 poses |
| 3,6–4,0 s | Pose de despegue sostenida | `C6` | 12, 2 poses |
| 4,0–6,0 s | Vuela y aterriza de pie | `C1` | 60, 60 poses |

## 8. Revisión antes de aprobar

- [ ] La cámara y el texto se mueven en todos los fotogramas.
- [ ] Cada cambio de cadencia tiene un motivo escrito y cae en un acento.
- [ ] Al avanzar fotograma a fotograma, los holds miden lo previsto y no hay mezcla entre poses.
- [ ] Cada pose sostenida se entiende como silueta.
- [ ] Los pies no patinan y el personaje no vibra con la cámara de seguimiento.
- [ ] Los *smears* duran 1 o 2 fotogramas.
- [ ] A velocidad normal y sin sonido, se nota el cambio de ánimo y no parece un video trabado.

La última prueba es la decisiva y se hace viendo el clip en movimiento, no con la *contact sheet*. Si parece trabado, corrige primero poses y espaciado; después sube un nivel.

## 9. Fuentes

1. [*Variety* vía Yahoo, 2019](https://www.yahoo.com/entertainment/spider-man-spiderverse-colored-outside-011653622.html): Josh Beveridge y Danny Dimian.
2. [WhatCulture, 2019](https://whatculture.com/film/how-spider-man-into-the-spider-verse-created-its-own-unique-look): Josh Beveridge.
3. [CG Spectrum](https://www.cgspectrum.com/blog/spider-man-into-the-spider-verse-how-they-got-that-mind-blowing-look): Jeff Panko, Geeta Basantani y Josh Beveridge.
4. [befores & afters, 2023](https://beforesandafters.com/2023/06/17/the-across-the-spider-verse-spider-punk-character-hobie-was-animated-with-different-frame-rates-for-different-parts-of-his-own-body-and-accessories/): Alan Hawkins, sobre la secuela.
5. [ComicBook.com, 2019](https://comicbook.com/marvel/news/spider-man-into-the-spider-verse-vfx-animation-break-down): resumen de un video de Corridor Crew, ajeno a la producción.
6. [Marilajane, 2024](https://marilajane.substack.com/p/into-the-spider-verse-animation-techniques): análisis de una autora ajena a la producción.
7. [*The Credits* (Motion Picture Association), 2014](https://motionpictures.org/2014/02/how-the-lego-movie-got-its-stop-motion-look/): *The Lego Movie*, animación en doses/treses y limitaciones físicas del juguete (Phil Lord, Chris McKay, Rob Coleman).
8. [*fxguide*, 2014](https://www.fxguide.com/featured/brick-by-brick-how-animal-logic-crafted-the-lego-movie/): *The Lego Movie*, *brick blur* y VFX de ladrillos en Animal Logic (Aidan Sarsfield).
9. [*Animation Magazine*, 2017](https://www.animationmagazine.net/2017/02/clicking-into-place/): *The Lego Batman Movie*, mezcla de cadencias (cuerpos en cuatros/seises, bocas en doses, acción en unos) y *brick blur* (Chris McKay, Rob Coleman).
10. [*fxguide*, 2017](https://www.fxguide.com/featured/the-batman-movie-keeping-it-real/): *The Lego Batman Movie*, *replacement animation*, sustitución de piezas/expresiones y *motion blur* selectivo en agua y paneos.

Para profundizar en el problema técnico de simular sobre animación escalonada: [charla de SIGGRAPH 2023](https://history.siggraph.org/learning/fitting-variable-rate-animation-into-a-modern-feature-film-pipeline-by-oskarsson-and-chazot).

**Pendiente:** no hay fotogramas de las películas (*Spider-Verse*, *The Lego Movie*, *The Lego Batman Movie*) en `references/`; la investigación se basa en entrevistas y cobertura técnica. La tabla de emociones y el *brick blur* se ajustarán con el primer clip piloto.
