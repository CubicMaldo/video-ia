# Brief del Episodio: test-1.0-mc

## Estado

Aprobado, exportado y **publicado por el usuario el 2026-12-21** en @cubictron, primer video del canal en unos 5 años. Archivo: `exports/test-1.0-mc_youtube.mp4`. Falta anotar el título usado, el enlace y si notificó a los suscriptores. Las métricas van en `episodes/retention-tracker.csv`.

## Datos

- **Título provisional:** Mundo al revés
- **Nicho / canal:** Minecraft faceless, comedia corta en 3D estilo tráiler.
- **Audiencia:** jugadores que ya esquilaron, movieron aldeanos en bote y armaron un trading hall. Reconocen el chiste sin que se explique. Scroll rápido en el móvil.
- **Trabajo del video:** entretener. También prueba la voz en off del canal.
- **Plataforma y formato:** Short vertical 1080x1920 a 24 fps, todo en Blender 4.5.
- **Duración:** 39,5 s (948 frames).
- **Palabras objetivo:** 90 (±10 %). El guion tiene 91.
- **Idioma:** español latino, narrador externo en tercera persona y pasado. El jugador es mudo.
- **Tono:** documental solemne que cuenta un absurdo en serio. Humor seco.
- **Tema (una idea):** los mobs le hacen al jugador lo que los jugadores les hacen a ellos.
- **Promesa:** ver hasta dónde llega el cambio de papeles.
- **Hook elegido:** "El primer huevo le pareció un accidente."
- **Payoff:** el jugador acaba en un trading hall de jugadores, junto a un vecino que lleva ahí desde la beta.
- **Objetivo:** compartidos y comentarios.
- **CTA:** ninguno hablado. El final enlaza con el primer cuadro en bucle.
- **Repetibilidad:** serie "mundo al revés", un oficio o granja distinta por episodio.
- **Debe incluir:** pollo que tira huevos antes de 10 s, aldeano que lo encierra y lo hace tradear como remate.

## Hooks (paso C)

| # | Hook | Estilo |
| :- | :-- | :-- |
| 1 | **El primer huevo le pareció un accidente.** | Bucle abierto |
| 2 | Ese día, el pollo tiró primero. | Contraste |
| 3 | Nadie le avisó que ahí jugaban los mobs. | Secreto |
| 4 | Llevaba tres segundos en ese mundo y ya lo atacaba un pollo. | Número de choque |
| 5 | Cometió el error de darle la espalda a un pollo. | Error |
| 6 | Entró a jugar y terminó en una granja. | Contraste |
| 7 | Este jugador está a punto de ser esquilado. | Promesa |
| 8 | En la aldea buscaban mercancía, y llegó él. | Bucle abierto |
| 9 | Todos los mobs de ese mundo tenían inventario. | Secreto |
| 10 | Su primer error fue confiar en el bote. | Error |

**Top 3:** 1 (la palabra "primer" promete un segundo y la imagen ya está pasando), 5 (absurdo claro, aunque regaña al personaje) y 2 (directo, pero gasta el chiste).
Sin sonido, el hook funciona por imagen: un huevo le revienta en la nuca a los 0,5 s.

## Escenas 3D (Blender)

1. Pradera: huevos, cerdo jinete y oveja.
2. Aldea: llegada y paseo en bote.
3. Celda: mostrador y cambio de ofertas.
4. Trading hall: la celda repetida en filas.

Motion graphics: un aviso, «¡Progreso obtenido! Empleo temporal», en la promesa del aldeano (`motion/aviso/`). El usuario ajustó su posición y su salida en FilmCraft y añadió la marca de agua @cubictron.

## Voz guía

- Toma en uso: `edit/voice.wav` (34,76 s), tiempos por palabra en `edit/voice.words.json`. Texto en `edit/guion.txt`.
- Otras tomas en `edit/tomas/`: `b` (36,55 s, más cinematográfica) y `v1_49s` (guion anterior, descartada por larga).

## Qué cambiar cuando entre la voz definitiva

1. Grabar `edit/guion.txt` por frases, dejando medio segundo entre ellas. Reemplaza a `edit/voice.wav`.
2. Transcribir de nuevo y comparar el inicio de cada frase con la columna "Frase" del storyboard.
3. Mover cada bloque de animación al inicio de su frase nueva. Cada cuadro tiene una pose final sostenida que se puede alargar o recortar sin tocar la acción.
4. Mantener los cuatro silencios: tras el segundo huevo, tras la lana, durante el cambio de ofertas y antes de "El vecino".
5. Si la voz pasa de 37 s, recortar primero "Por suerte" y después "aunque no había agua cerca" (el cuadro 11 ya lo muestra).
6. Poner los tiempos nuevos en `frases` de `edit/montaje.json`, mover `edit/test-1.0-mc.fcproj` a otra carpeta y ejecutar `python ../_shared/tools/montaje.py episodes/test-1.0-mc`: rehace cortes, subtítulos y volumen. Los cambios hechos a mano en FilmCraft no se conservan. "Apuntado" debe terminar antes del huevazo del segundo 5,67.
7. Volver a pasar `tools/master-audio.ps1` y `tools/qa-export.ps1`.

## Peticiones y cambios

Todo es del 2026-12-21. «Pieza» remite a [docs/PIEZAS.md](../../docs/PIEZAS.md).

| Etapa | Qué pidió | Qué se hizo | Dónde quedó |
| :-- | :-- | :-- | :-- |
| Lámina | Que codos y rodillas no se doblen, y quitar la boca del cerdo | Extremidades de un solo bloque; mobs sin rasgos añadidos | `mc_lib.Char`, FALLO en `check_scene.py` |
| Lámina | Caña y tijeras hacia el otro lado: reflejar, no girar | Reflejo en X | Pieza `rider`; regla del skill |
| Lámina | Aldeano del fondo con los brazos cruzados, misma textura | Modelo de Java | `Char.cross_arms` |
| Lámina | Cielo como la referencia y con bruma | Degradado medido, nubes planas y bruma | `mc_lib.world`, `haze` |
| Borrador | Dolly zoom fluido que no se detenga, con pasto al lado de la gallina | Curva por cuadro hasta el corte; fuera los huevos de la derecha | Pieza `dolly` |
| Borrador | Del cerdo a la oveja y del huevo a la gallina sin cortes | Dos tomas continuas; Steve se voltea y camina antes del corte | Regla del flujo común |
| Borrador | Que se entienda cómo sube al bote | Golpe, caída y asiento, paso a paso | Pieza `sube_al_bote` |
| Borrador | La mesa se rompe con grietas y partículas planas, sin encogerse (dos veces) | `destroy_stage` y esquirlas | Pieza `rompe`, FALLO en `check_scene.py` |
| Borrador | Más fuerza en el huevo final | Entra grande y cae casi en cámara lenta | `shots.py`, `# 19` |
| Voz | Sin respiraciones | Silencio limpio en la misma toma | `voice-clean.py` |
| Render | Salir de Colab sin voz | Video limpio; el audio va aparte | Etapa 5 |
| Render | Insistir con la GPU L4 | Volver a pedirla ante el error 503 | `docs/COLAB.md` |
| Sonido | Primero los del juego con `mc-assets.ps1`, después los externos | Dos capas separadas | Etapas 6 y 7, recetas de `mc_sfx.py` |
| Montaje | Voz y subtítulos en FilmCraft, no por script | Proyecto editable | `montaje.py` |
| Montaje | No exportar; dejarlo en el timeline | Se exporta solo si lo pide | Etapa 9 |
| Montaje | El aviso va en el tradeo, no en la llegada a la aldea | Movido a la promesa del aldeano | Regla de subtítulos y gráficos |
| Exportar | Máxima calidad para YouTube | H.264 crf 14, −14,1 LUFS, −1,9 dBTP | `export-timeline.ps1` |
| Publicar | Título, descripción, etiquetas y si notificar | Textos en el chat; quedó a su elección notificar | Etapa 10 |
| Publicar | No confía en una respuesta de YouTube de 2024 | Se retiró la recomendación basada en ella | Regla de publicación |
| Flujo | Que esta sea la forma de trabajar en todos los nichos | Flujo común y plantillas | `_shared/WORKFLOW.md` |
| Flujo | Arreglar la ruta de `transcribe.ps1` | Ruta relativa al repositorio | `_shared/tools/transcribe.ps1` |
| Flujo | No mantener una sola sesión por capítulo; abrir subsesiones dentro de la principal | Una subsesión por bloque, en la misma carpeta y de a una | «Sesiones» en `_shared/WORKFLOW.md` |
| Flujo | Reutilizar lo pesado sin perder calidad | Librería, un comando por etapa y reglas de ahorro; la escena reconstruida es idéntica a la aprobada | `docs/PIEZAS.md`, `mc_shots.py` |
