# Brief del Episodio: ep02-golem-3-bloques

Flujo: `_shared/WORKFLOW.md` y `docs/WORKFLOW.md`. Modelo: `episodes/test-1.0-mc`.

## Estado

Marcar solo cuando el usuario apruebe, con la fecha.

- [x] Historia (guion y storyboard escrito): aprobada el 2026-12-22, con los ajustes de abajo
- [x] Lámina: en Blender, aprobada el 2026-12-22
- [x] Animación en borrador: aprobada el 2026-12-22 (v5)
- [x] Render final limpio: 2026-12-22, Colab T4, igual al borrador aprobado
- [x] Sonidos de Minecraft: aprobados el 2026-12-22
- [x] Sonidos externos: aprobados el 2026-12-22, sin música
- [x] Montaje en FilmCraft: aprobado el 2026-12-22, con los zooms y movimientos que añadió el usuario
- [x] Exportar: 2026-12-22, `exports/ep02-golem-3-bloques_youtube.mp4` (30,6 s, -14,2 LUFS, -2,1 dBTP, QA en PASS)
- [x] Publicado: 2026-12-22 (avisado por el usuario; falta título usado y enlace)

## Datos

- **Título provisional:** La regla de los 3 bloques
- **Nicho / canal:** Minecraft faceless, comedia corta en 3D estilo tráiler (@cubictron).
- **Audiencia:** jugadores que alguna vez se subieron a tres bloques de tierra para salvarse de un Golem. Quien no juega lo entiende igual: la voz explica la regla en una frase y la imagen muestra que funciona antes de que falle.
- **Trabajo del video:** entretener.
- **Plataforma y formato:** Short vertical 1080x1920 a 24 fps, todo en Blender 4.5.
- **Duración:** 30,6 s (734 cuadros) en el montaje, con los cortes del usuario; el render limpio tiene 779.
- **Palabras objetivo:** 90 (±10 %). El guion tiene 85.
- **Idioma y narrador:** español latino, narrador externo en tercera persona y pasado. El jugador es mudo.
- **Tono:** documental solemne que cuenta un absurdo en serio. Humor seco.
- **Tema (una idea):** el truco de los tres bloques contra el Iron Golem, hasta que el Golem pone uno.
- **Promesa / pregunta central:** si todos sabemos cómo salvarnos de un Golem, ¿qué va a salir mal?
- **Segunda pregunta (a mitad del video):** ¿qué va a hacer el Golem con la flor?
- **Hook elegido:** "Solo iba a tocar la puerta. El aldeano abrió antes."
- **Cierre / Payoff:** el Golem pone un bloque bajo sus pies. Tres menos uno: "Le quedaban dos". El puño llega, el jugador se tiñe de rojo y sale volando. Corte seco.
- **Bucle:** el video cierra con el jugador en rojo por un puñetazo y abre con el aldeano en rojo por otro. Misma composición y mismo sentido.
- **Objetivo:** compartidos y comentarios.
- **CTA:** ninguno hablado.
- **Repetibilidad:** un truco que todos conocen por episodio, y el mob que encuentra cómo contestarlo.
- **Referencias específicas:** las citadas por cuadro en `boards/storyboard.md`.

## Hooks (paso C)

| # | Hook | Estilo |
| :- | :-- | :-- |
| 1 | **Solo iba a tocar la puerta. El aldeano abrió antes.** | Bucle abierto |
| 2 | Todo empezó porque una puerta se abrió hacia afuera. | Secreto |
| 3 | Tenía tres bloques de tierra y ninguna preocupación. | Contraste |
| 4 | Contra un Golem bastan tres bloques de tierra. Bastaban. | Contraste |
| 5 | Se burló de un Golem desde muy poca altura. | Error |
| 6 | Tres bloques lo separaban de media tonelada de hierro. | Número de choque |
| 7 | Este jugador está a punto de regalarle una flor a un Golem. | Promesa |
| 8 | El error no fue pegarle al aldeano. Fue la flor. | Error |
| 9 | El Golem llevaba años pensando en esos tres bloques. | Secreto |
| 10 | La regla era simple, y el Golem también la conocía. | Bucle abierto |

**Top 3:**

1. **El 1.** La voz cuenta como un malentendido de cortesía lo que la imagen muestra como un puñetazo. No revela nada del final.
2. **El 10.** Abre una buena duda, pero adelanta que el Golem va a responder.
3. **El 5.** El más claro sin contexto, aunque regaña al personaje.

El 6 se descarta por el dato: el peso del Golem no tiene fuente.
Sin sonido, el hook elegido funciona por imagen: en el cuadro 1 el puño ya está en la nariz del aldeano y hay un Golem de espaldas detrás.

## Escenas 3D (Blender)

1. Puerta de una casa de la aldea.
2. Calle de la aldea: persecución.
3. Cruce de caminos: la torre de tres bloques.

Motion graphics: ninguno.

## Voz guía

- **Toma en uso:** `edit/voice.wav` (35,51 s), toma `h`, voz `es-419-commercial-4`. Texto en `edit/guion.txt` y tiempos por palabra en `edit/voice.words.json`.
- **Estilo pedido:** "documentalista solemne y grave con humor seco, narra con calma pero avanza rápido, sin alargar vocales ni finales de frase".
- **Respiraciones:** `voice-clean.py` no encontró ninguna.
- **Otras tomas** en `edit/tomas/`: `i` (35,5 s) y `j` (37,9 s), con el mismo texto; `a_42s` a `g`, con narraciones anteriores.
- **Colocación en el video:** `frases` de `edit/montaje.json`. Recorta pausas entre frases y abre los silencios del remate.
- **Qué cambiar cuando entre la voz definitiva:** transcribir de nuevo, poner los inicios nuevos en `frases` y mover cada cuadro al inicio de su frase. Respetar dos silencios: la caída de la flor y el bloque del Golem.

## Peticiones y cambios

Una fila por corrección del usuario. Si puede repetirse, también va al flujo o a una herramienta.

| Etapa | Qué pidió | Qué se hizo | Dónde quedó |
| :-- | :-- | :-- | :-- |
| Historia | Evaluar y ajustar el storyboard antes de la lámina | Recorte de 0,5 s en cuadros 15–17 (37,0 → 36,5 s), SFX de anticipación al sacar el bloque, eje derecho fijado en cuadro 14, altura real del Golem en cuadro 16, aclaración de 13 tomas (18 cuadros), chequeos de lectura móvil/mano izquierda y `lamina.json` completo | `boards/storyboard.md`, `script.md`, `edit/montaje.json`, `boards/lamina.json` |
| Historia | Aprobar el storyboard y el guion ajustados, con la lámina en Blender | `boards/storyboard.md` en disco estaba en la versión de 37,0 s; se le aplicaron los ajustes de la fila anterior a partir de `script.md`, `edit/montaje.json` y `boards/lamina.json` | `boards/storyboard.md` |
| Lámina | Aprobada (2026-12-22). Reescribir la narración con la misma premisa y `/humanizer` | Texto nuevo aprobado el mismo día. Voz nueva (toma `f`), frases recolocadas y planos 1 y 10 ajustados a la toma; la versión anterior queda en `edit/tomas/` | `edit/guion.txt`, `edit/montaje.json`, `boards/`, `script.md`, `blender/shots.py` |
| Animación (v1, 2026-12-22) | El Golem no alcanza al jugador ni está en su eje; falta el tinte rojo al golpearlo | Golem, su bloque y la torre en el mismo eje, a un bloque de distancia. En el 18 el puño llega, el jugador se tiñe de rojo y sale volando; 8 cuadros más | `blender/shots.py`, planos 9, 10, 15 y 18 |
| Animación (v1) | Lámparas mal hechas: dos vallas y un bloque de lámpara del juego | `farol()`: dos vallas de roble oscuro y lámpara de redstone encendida | `tools/blender/mc_sets.py` |
| Animación (v1) | En el 3 no se ve la cara y el Golem se nota pasivo | Tres cuartos a la altura de los ojos; gira hacia el jugador y pisa fuerte dos veces. También camina inclinado y agita los brazos al llegar | Planos 1, 3 a 6 y 9 |
| Animación (v1) | Temblor suave cuando el Golem camina o corre | `tiembla()`: sacudida corta en cada pisada, más fuerte cuanto más cerca | `tools/blender/mc_moves.py` |
| Animación (v1) | La distancia entre jugador y Golem salta del 4 al 5 | El 4 pasa a ser frontal y el Golem avanza a un solo ritmo del 4 al 6 | `avanza()` en `blender/shots.py` |
| Animación (v2, 2026-12-22) | Narración: volver a lo físico en los tres bloques, frases más secas y sin repetir "flor" | Tres frases cambiadas y voz nueva (toma `h`); huecos recortados y silencio del Golem de 2,8 a 2,1 s | `edit/guion.txt`, `edit/montaje.json` |
| Animación (v2) | Los tres bloques de la torre no se cuentan | Tierra del pack con el borde de cada cara más oscuro | `tierra_marcada()` en `blender/shots.py` |
| Animación (v2) | El Golem salta de sitio entre planos y no se le ve contar | Una sola posición del 8 al 16 y torre completa en el 13 y 14 | Planos 6 a 15 |
| Animación (v2) | El bloque del Golem roza la torre y cambia de tamaño | Un solo bloque de tamaño real: sale de atrás, lo apoya y se desliza bajo sus pies | Plano 15 |
| Animación (v2) | Brazos cruzados que no se leen y vuelo final doblado | Manos a la espalda; cuerpo recto en el vuelo | Planos 6, 9, 10, 13, 15 y 18 |
| Animación (v2) | Salto de escala del 5 al 6, caras inexpresivas, faroles pegados a la acción, giro brusco del 3 y carrera poco exagerada | Tres cuartos en el 6; caras `aburrido` y `asombro`; faroles recolocados; pose intermedia en el 3; carrera inclinada con braceo | `tools/blender/mc_faces.py`, `blender/shots.py` |
| Animación (v3, 2026-12-22) | Unir la huida y el momento en que saca el bloque de tierra | Una sola toma: corre, se endereza, saca el bloque de detrás de la espalda y lo lanza | Plano 4 de `blender/shots.py` (cuadros 4 y 5) |
| Animación (v3) | El Golem atraviesa la puerta | Camina por el centro de la calle y arranca ya pasada la puerta. La hoja se corrió unos centímetros, porque también la rozaban el aldeano y el jugador en el plano 1. Revisión automática nueva | `blender/shots.py`, `_shared/tools/check_scene.py` |
| Animación (v4, 2026-12-22) | Corrección propia: las manos a la espalda se abrían hacia los lados | Brazos girados hacia dentro, con las manos juntas detrás | `ATRAS` en `blender/shots.py`, planos 6, 9, 10, 13 y 15 |
| Sonidos de Minecraft (2026-12-22) | Capa aprobada, con la última frase adelantada para que el golpe no tape el «dos» | «Le quedaban dos» entra en 30,96 s en vez de 31,21 s | `edit/sfx_minecraft.py`, `edit/montaje.json` |
| Sonidos externos (2026-12-22) | Con la curva de retención del episodio anterior: golpe seco desde el cuadro 1; tensión creciente desde el 89 que se corta en seco con Steve aburrido arriba; golpe final con peso y sin cola, para cortar cerca del cuadro 773–775 y empalmar con el 1 | Golpe en la primera muestra; subida de tensión de 270 a 375 cortada en seco; golpe en 762 y aire del vuelo hasta el final | `edit/sfx_externos.py` |
| Sonidos externos | Aprobados sin música | Se quitó el tema que crecía de 89 a 376. De 89 a 270 la tensión queda en los pasos del Golem | `edit/sfx_externos.py` |
| Montaje (2026-12-22, aprobado) | Corte final cerca del cuadro 773–775, pedido en la etapa de sonidos | Corte en el 774 en todas las pistas. Subtítulos movidos donde tapaban algo: huida y bloque lanzado (296 px), bota (1065), flor (135) y cuenta de bloques (785). «Dos» se queda hasta el corte | `edit/montaje.json`, `edit/subtitulos.txt`, `edit/ep02-golem-3-bloques.fcproj`, `_shared/tools/montaje.py` |
| Montaje (2026-12-22, aprobado) | El usuario recortó el render: 20 cuadros en el golpe a la tierra y 20 en la cuenta de Steve, para que la acción no se frene al cambiar de plano. Pidió ajustar voz, sonidos y subtítulos | «El Golem pegó» termina en el golpe y «donde pudo» va después. «El jugador también contó» se adelanta a antes de que el Golem caiga sobre su bloque. Se quitan tres sonidos cuyo cuadro ya no está | `edit/montaje.json`, `edit/ep02-golem-3-bloques.fcproj`; sus cortes, en `edit/_backups/ep02-golem-3-bloques_cortes-usuario.fcproj` |
| Flujo (2026-12-22) | Render y voz en el timeline desde el principio; sonidos y subtítulos en clips sueltos, para editarlos sin ayuda | Aplicado aquí y escrito en el flujo común | `_shared/WORKFLOW.md`, `_shared/tools/montaje.py`, `_shared/tools/sfx_mix.py` |
| Montaje (2026-12-22, aprobado) | Volver a la Minecraft Bold de `test-1.0-mc` en todos los subtítulos y bajar los tres de la flor, que la interfaz de Shorts podía tapar | 49 subtítulos en `Minecraft ES` (copia de la Bold con «é», mayúsculas acentuadas y comillas, instalada solo para el usuario). «el jugador / le tiró / una flor» pasan de 135 a 1130 px. No cambiaron cortes, tiempos, voz ni sonidos | `assets/fonts/MinecraftES-Bold.otf`, `assets/subtitulos.json` |
| Montaje (2026-12-22) | Marca de agua `@cubic.tron` en fuente Minecraft, en un punto seguro | Pista V3 del montaje, centrada a 1430 px, 46 px, 65 % de opacidad, los 734 cuadros | `edit/ep02-golem-3-bloques.fcproj` |
| Exportación (2026-12-22) | Exportar en buena calidad para YouTube, TikTok e Instagram | Un solo master 1080x1920 (H.264 CRF 14, 23 MiB) para las tres. Marca de agua al 50 % y sin contorno, ajustada por el usuario | `exports/ep02-golem-3-bloques_youtube.mp4` |
