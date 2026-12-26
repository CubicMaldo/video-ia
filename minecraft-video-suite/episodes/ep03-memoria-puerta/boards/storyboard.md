# Storyboard: "¿A qué iba yo?" (9:16, 11,5 s, 24 fps, 276 cuadros)

**Idea:** Steve sale de casa con el hacha en la mano y, al cruzar el arco, la línea que dice a qué iba se queda dentro.
Busca la respuesta en todas partes menos detrás de él; vuelve, se acuerda, sale y la pierde otra vez.

Estado: **historia aprobada el 2026-12-22**, con las correcciones de la lámina ya incorporadas (sección «Los textos»). Sin voz: no hay voz guía, `facts.md` ni conteo de palabras.

## Lo que sostiene el chiste

- **El hacha.** Steve la lleva todo el video. Afuera la mira y no le dice nada. El público lee «madera» detrás de él.
- **Nunca mira atrás.** Izquierda, derecha, el horizonte y el hacha, pero no la casa. Cuando por fin se gira, va mirando el suelo.
- **La respuesta está a la vista.** Se lleva las manos a la cabeza con «madera:» legible a su lado.
- **En la última toma se para en otro sitio** y «madera:» queda a la vista, al lado de su cara. Ahí corta.
- **Verbo de movimiento:** cruzar. **Momento firma:** el primer corte, cuando falta la línea.

## Los textos (corrección del usuario, 2026-12-22)

Como en el Reel: el de delante parece puesto en edición y el de detrás casi no llama la atención.

- **Las líneas:** «Tu memoria cuando / sales de tu casa / a farmear madera:». Son más cortas que las de la historia para que las letras quepan más grandes.
- **Fuente:** la pixel original del juego, blanca, con contorno negro grueso y sin caja, en los dos textos.
- **Texto de delante:** un rótulo plano de video, siempre en el mismo sitio y por encima de todo. Ocupa el 79 % del ancho, con 112 px libres a cada lado, y va de 1131 a 1419 px de alto (hasta 1316 con dos líneas).
- **Texto de detrás:** espejado, dentro de la casa en las tomas 2 y 4 (completo) y afuera en la 3 (corto). Desenfocado (sin perder «madera:» a tamaño celular), casi del ancho del arco y a la altura de la cara y el pecho de Steve. Steve y el arco lo tapan de verdad.
- **Toma 1:** solo el rótulo, sin texto al fondo, para guardar la sorpresa.

## Medidas

Las de `blender/shots.py` tras la corrección de la lámina. +Y va hacia fuera.

| Elemento | Posición | Tamaño |
| :-- | :-- | :-- |
| **Cámara de dentro** (tomas 1 y 3) | x=0,5, en el eje del arco; y de -13,4 a -13,0; altura 0,95; 35 mm; 3° hacia arriba | |
| **Cámara de fuera** (tomas 2 y 4) | x=0,5; y de 8,1 a 7,6 (7,9 en la 4); altura 1,3; 63 mm; 0,7° hacia arriba | |
| **Texto de detrás, dentro** | y=-6,75, centro x=0,5, desde z=0,93 | 2,75 bloques de ancho; el arco mide 3 |
| **Texto de detrás, fuera** | y=-2,0, centro x=0,5, desde z=1,1 | 3,5 bloques de ancho |
| **Steve afuera** | y=-0,2; x=0,02 (toma 2) y x=0,06 (toma 4) | 1,89 de alto, cerca del 40 % de la altura |

- **Cerco y puerta:** las cercas de los lados no se mueven. La puerta es la de la casa (x de 0 a 1), con dos hojas que giran hacia fuera sobre su poste, como en el juego. Está cerrada en el cuadro 1 y abierta desde el 20 hasta el final.
- **Cámaras:** avanzan despacio y a velocidad constante hasta el corte, siempre dentro del salón o sobre el camino.
- **Los textos de detrás no se mueven** en toda la toma: están en la escena.

**Cadencia a 24 fps:** `C1` = 1 cuadro por pose, `C2` = 2, `C3` = 3, `C6` = 6. Cámara y textos van en todos los cuadros. Sin *motion blur*. Brazos y piernas rígidos; las caras cambian solo ojos y cejas.

## Cuadros

### Toma 1. Adentro, mirando hacia fuera (0,0–1,5 s)

Rótulo: las tres líneas. Al fondo, ningún texto.

| # | Tiempo (cuadros) | Pose y foco | Acción hasta el siguiente | Cadencia | Sonido | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | 0,0–0,5 (1–12) | Steve ya está entero en cuadro, a mitad de zancada y con el hacha en alto (foco: texto completo) | Cruza en diagonal hacia el arco, por detrás del rótulo. Cara `neutral`, decidido | `C2` (sabe a qué va) | Música desde la primera muestra; pasos en madera | Sin corte |
| 2 | 0,5–1,5 (13–36) | De espaldas, en el arco, hacha en la mano derecha (foco: Steve) | Baja los brazos y abre la puerta del cerco de un golpe; las dos hojas se pasan de largo y rebotan. Él ni se entera. Pose final: un pie ya en el pasto | `C2`; puerta `C1` | Puerta de cerco que se abre de golpe (cuadro 20); el paso cambia de madera a pasto | Corte en la zancada |

### Toma 2. Afuera, mirando hacia dentro (1,5–7,0 s)

Rótulo: «Tu memoria cuando / sales de tu casa», en el mismo sitio. Espejadas en el arco y desenfocadas: las tres líneas.

| # | Tiempo (cuadros) | Pose y foco | Acción hasta el siguiente | Cadencia | Sonido | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- |
| 3 | 1,5–2,3 (37–56) | De frente, saliendo con la misma zancada (foco: Steve; al rótulo le falta una línea) | Dos pasos firmes, el tercero más corto, y se clava a la derecha del cuadro. Parpadea. «madera:» se lee a su lado | `C2` | Dos pasos en pasto. **La música se corta en 2,25 s, con el parpadeo** | Sin corte |
| 4 | 2,3–3,3 (57–80) | Brazos separados, manos a la altura de la cintura (foco: ojos) | Mira a un lado, espera, mira al otro. `mirar_izq`, `mirar_der`. Pose final: de frente, `aburrido` | `C2` (todavía cree que le va a salir) | Silencio | Sin corte |
| 5 | 3,3–4,3 (81–104) | Mano izquierda en la frente, como visera (foco: mano) | Inclina la cabeza, mira a un lado (`mirar_der`) y busca en el horizonte, muy serio. Se estira un poco. Nada | `C2` | Silencio | Sin corte |
| 6 | 4,3–5,3 (105–128) | Levanta el hacha a un lado, con la hoja de perfil (foco: hacha) | La mira, con las pupilas en la hoja (`mirar_izq`). Inclina la cabeza a un lado, luego al otro. Parpadea. Nada | `C3` (duda) | Silencio | Sin corte |
| 7 | 5,3–6,3 (129–152) | Las dos manos a la cabeza, `asombro` (foco: cara) | «madera:» se sigue leyendo a su lado. Se queda así y sacude la cabeza una vez | `C6` los primeros 12 cuadros (shock), después `C3` | Silencio | Sin corte |
| 8 | 6,3–7,0 (153–168) | Se le caen los brazos, `triste` (foco: hacha arrastrada) | Se da la vuelta mirando el suelo y camina hacia el arco, directo a la respuesta, sin levantar la vista | `C3` (derrota) | Silencio hasta el corte: 4,75 s en total; en el Reel son 4,7 | Corte al cruzar |

### Toma 3. Adentro, mirando hacia fuera (7,0–9,5 s)

El rótulo recupera la tercera línea. Espejadas afuera y desenfocadas, sobre la pradera: las dos cortas. Steve tapa la parte del centro.

| # | Tiempo (cuadros) | Pose y foco | Acción hasta el siguiente | Cadencia | Sonido | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- |
| 9 | 7,0–8,3 (169–198) | Viene de frente, cabizbajo (foco: Steve bajo la linterna) | Ya pasó la puerta: tres pasos cortos arrastrando los pies y se detiene. Levanta la cabeza de golpe: `sorpresa` | `C3` al entrar; `C2` desde que se detiene (se acordó) | Pasos arrastrados en madera. **La música vuelve en 7,3 s** | Sin corte |
| 10 | 8,3–9,5 (199–228) | Hacha en alto, `feliz` (foco: hacha) | Sostiene el hacha arriba medio segundo, gira en tres poses y sale corriendo | `C2` | Aire corto del hacha; pasos rápidos en madera y, al cruzar la puerta, en pasto | Corte en la zancada |

### Toma 4. Afuera, mirando hacia dentro (9,5–11,5 s)

Otra vez dos líneas en el rótulo y tres espejadas y desenfocadas detrás. «madera:» queda libre, junto a su cara.

| # | Tiempo (cuadros) | Pose y foco | Acción hasta el siguiente | Cadencia | Sonido | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- |
| 11 | 9,5–10,5 (229–252) | Sale a la carrera, `feliz`, y levanta el hacha para talar (foco: hacha) | Toma impulso para dar el hachazo y se queda con el brazo arriba | `C2` | Dos pasos en pasto; la música sigue | Sin corte |
| 12 | 10,5–11,5 (253–276) | Quieto con el hacha en el aire. «madera:» queda a la izquierda de su cara y los ojos se van a la derecha: `mirar_der` (foco: «madera:») | Baja los brazos abiertos y ladea la cabeza, `aburrido`: otra vez no sabe. **Corte en seco con los brazos todavía abiertos** | `C6` 12 cuadros (se le borró), después `C2` | La música llega viva al corte | Bucle al cuadro 1 |

## Bucle

- **Historia:** el cuadro 12 termina sin saber a qué iba y el 1 empieza dentro, decidido. Se entiende que volvió a entrar.
- **Música:** suena de 7,3 a 11,5 s y de 0,0 a 2,25 s. Es un solo fragmento de 6,45 s partido en el corte, así que al repetirse suena seguido.
- **Imagen:** el corte del 12 al 1 es igual que los otros tres, de fuera a dentro.

## Fondo de las tomas 1 y 3

**Un roble** en la colina, a la izquierda (x=-4, y=31), en Bare Bones como el resto del mundo. Probado: el tronco y la copa se ven por el arco sin estorbar al texto. Dos nubes planas y un azul más profundo separan el árbol y el marco del cielo. La madera también está delante de él. Sin granja: añade detalles pequeños detrás del texto y apunta a la comida.

## Test del primer cuadro, sin sonido

Se leen las tres líneas y Steve ya va corriendo. Parece un video normal con su rótulo. La rareza llega a los 1,5 s: falta una línea y, si uno mira bien, está detrás de él, al revés.
