# Piezas reutilizables de Minecraft

Búscala aquí antes de escribir una pose, un lugar, un movimiento de cámara o un sonido. Casi todo salió de `test-1.0-mc`, aprobado cuadro por cuadro; el número de cuadro es el de su [lámina](../episodes/test-1.0-mc/boards/lamina.jpg). Lo de `ep02-golem-3-bloques` va marcado como `ep02`, con los cuadros de la [suya](../episodes/ep02-golem-3-bloques/boards/lamina.jpg), y lo de `ep03-memoria-puerta` como `ep03`.

**Una pieza es el punto de partida, no el resultado.** Ajusta tiempos, ángulos, cadencia y encuadre a la historia nueva. No repitas el mismo gesto dos veces en un video ni la misma combinación de lugar, cámara y gesto entre episodios. Si la escena pide algo que no está, se crea y, cuando el usuario la apruebe, se suma aquí. Lo de `ep04-sift` está al final, todavía sin aprobar.

## Gestos: `gesto(nombre, cuadro, loc, rz)` en `tools/blender/mc_moves.py`

| Nombre | Qué pasa | Cuadro | Sonido con receta |
| :-- | :-- | :-- | :-- |
| `golpe_nuca` | Golpe por la espalda, mano a la nuca y giro | 1 | Juego y externo |
| `busca_culpable` | Mira a los lados y encoge los hombros | 2 | |
| `gallina_apunta` | La gallina se gira, apunta y suelta | 3 | Juego y externo |
| `huevazo_cara` | Impacto de frente y caída de espaldas | 4 | Juego y externo |
| `saludo_ignorado` | Saluda y baja la mano | 6 | |
| `oveja_esquila` | La oveja llega a saltos y da dos tijeretazos | 7 | Juego y externo |
| `palpa_calva` | Se palpa la cabeza con las dos manos | 8 | Juego |
| `decepcion` | Se le caen los brazos | 9 | |
| `sube_al_bote` | Golpe de proa, caída y asiento | 10 | Juego y externo |
| `mira_paredes` | Mira a los lados y arriba mientras lo encierran | 12 | |
| `ofrece` / `aldeano_evalua` | Extiende el objeto; el aldeano lo rechaza | 13 | |
| `aldeano_celebra` | Ve el objeto y salta | 15 | Juego y externo |
| `recibe_y_mira` | Toma algo y lo levanta | 16 | |
| `palmada` / `recibe_palmada` | Dos palmadas en la cabeza | 16 | Juego y externo |
| `mira_arriba` | Levanta la cara hacia lo que cae | 19 | |

## Caras: `face(personaje, cuadro, expresión)` en `tools/blender/mc_faces.py`

Cambian los ojos y, en algunas, las cejas; la boca queda fija. Son píxeles de la skin, sin geometría. Aspecto aprobado: [hoja](../references/caras-2d/hoja.png).

`neutral`, `parpadeo`, `mirar_izq`, `mirar_der`, `sorpresa`, `enojado`, `triste`, `feliz`, `golpe`, `aburrido` (ep02, 8) y `asombro` (ep02, 17). Las dos últimas no están en la hoja.

```python
from mc_faces import face
p = ch(4, "player")
face(p, 137, "golpe")
face(p, 150, "triste")
```

- El cambio es en seco y dura hasta la siguiente llamada. Un parpadeo son dos: `parpadeo` y, 2-3 cuadros después, la cara anterior.
- `mirar_izq` y `mirar_der` son las de la pantalla, con el personaje de frente.
- Sirve para Steve, `bald` y `alex`. No para aldeanos ni animales.
- Solo se repiten los planos que la usan.

## Acciones y cámara: `mc_moves.py`

| Función | Para qué | Cuadro |
| :-- | :-- | :-- |
| `dolly` | Dolly zoom que no se detiene hasta el corte | 3 |
| `smooth` | Avance de cámara suave dentro de una toma continua | 1-2, 19 |
| `lanza` + `burst` | Objeto lanzado y salpicadura (de `mc_look`, después de `camera`) | 1, 4 |
| `rompe`, `mine`, `put`, `table` | Romper y poner un bloque con grietas y esquirlas; sonidos `golpe_mesa`, `rompe_mesa` y `pone_mesa` | 14 |
| `rowing` con `boat` | Remar | 10, 11 |
| `rider`, `seat` | Cerdo montado en un jugador | 5, 6 |
| `corre`, `walk`, `picotea` | Correr con los brazos en alto, caminar, picotear | 9, 1, 2 |
| `tiembla` | Temblor suave de cámara en cada pisada de un mob pesado | ep02, 3 a 8 |

## Lugares y materiales

| Pieza | Dónde |
| :-- | :-- |
| `meadow`, `village`, `hall` (con `CELLS`), `house`, `tree`, `lantern`, `farol`, `ground`, `flora` | `tools/blender/mc_sets.py` |
| Personajes rígidos (también `golem`), `cross_arms`, `hold`, cielo, bruma, nubes, `chips`, `crack`, `lamp` | `tools/blender/mc_lib.py` |
| Render y color aprobados (30 fps por defecto), visibilidad por plano | `tools/blender/mc_episode.py` |
| Look de tráiler por plano: luz, niebla, volumen, materiales, oclusión ambiental, motas y color. Solo se ve en `lamina-final` y `colab`; lámina y borrador salen sencillos | `activa` en `tools/blender/mc_look.py`; [guía](../references/minecraft-official-trailers-style.md) |
| Lo que suelta el ichor: almas que suben y burbujas que revientan en gotas, sin tapar a los personajes | `ichor(n, almas, gotas)` en `tools/blender/mc_look.py`, con el plano ya montado; en `ep04-sift`, planos 1 y 3 a 6 |
| Objeto que emite (rayo, cristal) con núcleo, borde, halo y luz | `mc_look.emisor` |
| Halo y luz en un farol o vela del terreno, por su posición en pantalla | `mc_look.fuente`, o el ajuste `fuentes` |
| Salpicadura con texturas del juego teñidas | `mc_look.burst` |
| Fluidez del personaje: solape, asentado, pasos, respiración y torso ladeado (`lado`) a partir de las poses clave, con un pie quieto al parar | `actua(p, claves, cadencia)` en `tools/blender/mc_vivo.py`, en lugar de `p.play`; todo `ep04-sift` menos el 18 |
| Pies clavados donde pisan y salto con caída de verdad, para pasos lentos o sustos donde un resbalón se nota | `clava(p, a, b, pasos)` y `bota(p, a, b, h)` de `tools/blender/mc_pasos.py`, después de `actua`; `ep04-sift` 8 y 19 |
| Rescate con peso: mordida, tirón que arranca la pierna de apoyo, caída que acelera, golpe seco y asentado | `c10`, cuadros 1766-1842, en `ep04-sift/blender/amistad.py` |
| Partículas planas: `burst` (cuadritos de color, solo episodios anteriores) y `particula` (corazón, llama, humo: cualquier textura de `textures/particle`) | `tools/blender/mc_particulas.py` |
| Terreno real de un save, con bloques de mods | `tools/blender/mc_world.py` (`extraer`, `terreno`) |
| Utilería con el modelo del juego y todas sus caras (cama, cofre, mesa…), en cualquier color | `bloques(col, celdas, nombre)` en `tools/blender/mc_world.py`; `cama` en `ep04-sift/blender/refugio.py` |
| Mobs de un mod con sus animaciones, y armadura | `tools/blender/mc_mobs.py` (`mob`, `clip`, `superpone`, `armadura`) |
| The Sift: cielo y niebla por marea, ichor, portal y `Lugar` para colocar el terreno en cada plano | `tools/blender/mc_sift.py` |
| **Explosión 2.5D con deformación pixelada de bordes** (nube/onda 2.5D sin humo realista + compositor que pixela y desplaza los bordes de los modelos situados enfrente + *impact flash* de 2–3 cuadros) | Receta en `references/skitlessq-style.md` §3 *(construir nodo reutilizable en `mc_episode.py` en el primer episodio con explosión)* |

Más particulares, para copiar de `episodes/test-1.0-mc/blender/shots.py` buscando el número: luces de interior (`def sala`), sala con decenas de celdas animadas (`# 17`), jugador cubierto de lana (`def neighbour`), objeto que cae casi en cámara lenta (`# 19`).

De `episodes/ep02-golem-3-bloques/blender/shots.py`: Golem furioso a paso constante (`def avanza`), tinte rojo de daño (`def rojo`), tierra con borde para contar bloques (`def tierra_marcada`), torre que crece (`def torre`), salto con bloque debajo (`def sube`), manos a la espalda (`ATRAS`), huir, sacar un bloque y lanzarlo como moneda en una sola toma (`# 4 y 5`), puñetazo del Golem que se queda corto (`# 9`) y que llega (`# 18`), flor que cae en la palma (`# 12`) y Golem que se pone un bloque debajo (`# 15 y 16`).

De `episodes/ep03-memoria-puerta/blender/shots.py`: traer un mundo real de otro `.blend` con texturas Bare Bones (`def mundo`, `def barebones`, `def bruma`), puerta de cerco con dos hojas que se abren de golpe (`def puerta` y `def c01`), texto desenfocado dentro de la escena (`def texto`), pies siempre a la altura del bloque que pisan (`def actua`), hacha en la mano vista de lado (`def steve`, `def giro`) y, en `def c02`, mano de visera, mirar el hacha y manos a la cabeza. El rótulo plano y el texto de fondo salen de `edit/textos.py`.

## De `ep04-sift`, lámina sin aprobar todavía

Revisado solo en imágenes fijas. Al aprobarse la lámina y el borrador, pasa a las tablas de arriba o se corrige. Todo está en `episodes/ep04-sift/blender/shots.py`, salvo lo que diga otra cosa.

| Pieza | Qué hace | Cuadro |
| :-- | :-- | :-- |
| `cuclillas` | Agachado con piezas rígidas: una pierna a plomo delante del pecho, la otra hacia atrás. Los pies no se mueven aunque cambie la inclinación | 1, 2 |
| `agachado` | Manos en las rodillas para recuperar el aliento, con las piernas a plomo | 6 |
| `MONTADO` | Sentado como en el juego: piernas al frente y abiertas, brazos hacia las rodillas | 10 |
| `c18` | Acostado sin poder dormir: se voltea a un lado, al otro, y se rinde mirando a cámara | 18, 18b |
| `c21` | Toma única que empieza cerrada y abre el lente sin mover la cámara; mob que sale del piso con la animación del mod | 2b, 2c |
| `c06` | Toma única que abre para dejar entrar a un segundo personaje | 6, 7 |
| `c01` | Objeto que cae a un líquido, se quema con llamas y humo planos y se hunde | 1, 2 |
| `c13` | Una luz que se apaga sobre ellos con la última pisada y otra que entra con el Sniffer, dentro de una sola toma | 13 |
| `mira` | Giro del terreno para que una dirección del juego quede al fondo del plano | todos |
| `casa` | Cuarto de la casa de `ep03` cargado en memoria, sin los bloques que estorban y sin tocar ese episodio | 18 |
| Partir la cabeza de un mob para abrir la boca (`tapa` del Blub, `mandibula` del Sniffer) | `modelo()` en `tools/blender/mc_mobs.py` | 13 a 16 |

## Sonido: `receta(nombre, cuadro)` en `tools/mc_sfx.py`

Mismo nombre y mismo cuadro que el gesto. `db`, `pan`, `pitch` y `room` la adaptan al plano. `python tools/mc_sfx.py` comprueba que las recetas siguen iguales a lo aprobado.

Del Golem (`ep02`), con el cuadro del contacto como referencia:

| Receta | Qué suena | Cuadro | Capas |
| :-- | :-- | :-- | :-- |
| `punetazo_aldeano` | Golpe desde la primera muestra y cuerpo que cae 23 cuadros después | 1 | Juego y externo |
| `toca_puerta` | Dos toques educados | 51 | Juego |
| `pisada_golem` | Paso grave con hierro que se oye en un teléfono | 109 | Juego y externo |
| `pone_tierra` | Bloque de tierra y pies encima; el cuadro es el de aparición del bloque | 323 | Juego |
| `golem_pega_tierra` | Impulso, brazo y puño contra la tierra | 439 | Juego y externo |
| `golem_cuenta` | Tres crujidos cada 8 cuadros, cada vez más graves | 638 | Juego |
| `golem_pone_bloque` | Saca el bloque y cae encima con un solo golpe | 697 | Juego y externo |
| `golem_golpea` | Golpe final sin cola y aire del vuelo hacia el corte; necesita 13 cuadros después | 762 | Juego y externo |
