# Look de los tráileres oficiales de Minecraft

Dirección visual de la suite desde 2026-12-24: luz, niebla, materiales, color y partículas. Se aplica con `tools/blender/mc_look.py`. Sale de las 18 hojas de [minecraft-official-trailers/](minecraft-official-trailers/) (un cuadro cada 2 o 3 s, según la hoja) y de medir sus cuadros. Son de terceros: solo uso local, no se copian a plantillas ni exports.

Resultado en `ep04-sift`: [look-antes-despues.jpg](minecraft-official-trailers/look-antes-despues.jpg).

Los cuadros se citan como `hoja minuto:segundo`; `17 0:04` es la hoja `17_26.3_wilderness-bound.jpg`, segundo 4. Y es la luminancia en pantalla, de 0 a 100: p10 son las sombras, p50 el medio y p90 las luces.

## Qué hacen los tráileres

| Rasgo | Dónde se ve | Medida |
| :-- | :-- | :-- |
| La luz principal entra de lado o en tres cuartos: una cara del cubo clara y la otra oscura | 17 0:00 a 0:28, 08 0:10 a 0:16 | De día, p10 de 9 a 27 y p90 de 70 a 91 |
| La sombra tiene color: púrpura, azul o vino frente a luz crema | 13 0:26 | Sombra `#362362`, luz `#f3daaf` |
| El personaje está en un claro de luz y el primer término, en sombra de follaje | 17 0:02 a 0:28 | 17 0:18: 8 / 14 / 39 |
| Aire que se nota: lo lejano pierde contraste y toma el color del cielo | 08 0:10, 02 0:12, 01 0:08 | El contraste baja de 0,6 cerca a 0,13–0,16 lejos |
| Dispersión alrededor de cada fuente, que se oscurece y satura hacia fuera | 05 0:04 (antorcha), 07 1:10 (luna), 03 0:08 (portal), 16 0:32 | La mitad del brillo al 10–15 % del ancho del cuadro; se nota hasta el 30 % |
| La fuente es casi blanca en el centro y de color en el borde | Lava, portales y rayos: 03, 04 0:10, 16 0:30 | Antorcha: `#d3883c`, luego `#773725`, luego `#4c211b` |
| Rincones, juntas y contacto con el suelo oscurecidos con suavidad | 18 0:40, 09 1:46 | A ojo |
| Aristas cortantes, con un bisel casi invisible que atrapa la luz | 09 1:46, 09 2:06, 17 0:40 | A ojo, comparando anchos |
| Partículas cuadradas en el aire, crema de día y cian bajo tierra | 12 0:00 a 0:08, 05 1:10 | Del 0,3 al 4 % del ancho |
| Poca profundidad de campo y viñeta fuerte | 14 0:44, 17 0:04 | A ojo |

La dispersión no es una bruma gris pareja. Es un halo por fuente, rayos donde algo recorta la luz y un velo que crece con la distancia.

## Cómo se aplica

El look solo se ve en `lamina-final` y `colab`. Mientras se deciden planos y animación, `lamina` y `borrador` salen sencillos, sin sombras ni efectos.

```python
import mc_look as K
K.activa({1: "pradera", 2: "cueva"}, {2: dict(lamparas=.9)})
begin(PLANOS)
```

Va antes de `begin` y sustituye a `S.niebla_en_materiales()`. El primer diccionario da la situación de cada plano y el segundo, ajustes de ese plano. Cambiar un ajuste repite solo ese plano; cambiar el código de `mc_look.py` repite todos los planos del episodio que lo usa. Un episodio que no llama a `activa` queda igual.

| Situación | Para | Sombras / medio / luces | Cuadro modelo | Valores principales |
| :-- | :-- | :-- | :-- | :-- |
| `dia` | Exterior de día normal | 10–25 / 30–71 / 70–91 | 08 0:10, 01 0:08 | Sol crema 5,2 a 50° del eje de cámara y 36° de alto; ambiente azul 0,5 |
| `pradera` | Exterior claro y fantástico (The Sift) | 10–27 / 40–60 / 65–77 | 17 0:00, 08 0:14 | Sol 5,4, ambiente lavanda 0,62, follaje 0,5 |
| `atardecer` | Sol bajo | 8–26 / 18–60 / 55–83 | 13 0:26 | Sol naranja 6 a contraluz (140°, 16° de alto), ambiente púrpura |
| `bosque` | Bajo árboles | 5–15 / 12–31 / 26–80 | 17 0:06, 0:18 y 0:28 | Follaje 0,8, haces 0,22 |
| `interior` | Cuarto o refugio | 4–13 / 10–28 / 25–75 | 07 1:28, 09 1:46, 14 0:32 | Ambiente 0,2, luz cálida de lado, contraluz azul |
| `cueva` | Bajo tierra | 2–10 / 3–22 / 12–61 | 05 0:04, 18 0:14 | Principal cálida a 80°, contraluz cian, niebla cian oscura |
| `ritual` | Escena oscura con una fuente protagonista | 2–10 / 5–20 / 40–80 | 06 0:00, 03 0:08 | Volumen 0,013 y resplandor alto |
| `fantasia` | Biomas fríos o mágicos | 3–23 / 7–40 / 23–75 | 18 0:14 | Sol frío 3, niebla azul, saturación 1,2 |

Los números de las tres columnas son los medidos en las referencias, salvo `pradera` y `ritual`, que ya son los nuestros. En lo oscuro nos quedamos en la parte alta: el video se ve en un teléfono.

`pradera`, `interior`, `cueva` y `ritual` están probadas en `ep04-sift`. `dia` está probada en la plantilla. `atardecer`, `bosque` y `fantasia` funcionan, pero solo se vieron en un cuadro de prueba cada una con el cielo azul de siempre, y ahí la niebla naranja o azul no casa con él: el cielo del episodio tiene que ser del color de la niebla. Hay que ajustarlas la primera vez que se usen.

### Ajustes por plano

| Campo | Qué cambia |
| :-- | :-- |
| `lado` | Lado de la luz: 1 derecha de la pantalla, -1 izquierda |
| `sol`, `sol_az`, `sol_el` | Color y fuerza; ángulo desde la cámara (0 de frente, 90 de lado, 180 a contraluz) y altura |
| `ambiente` | Color y fuerza de la luz de relleno. Es lo primero que se sube si la sombra no se lee |
| `lamparas` | Multiplica las luces que ya puso `shots.py` |
| `luces` | Lista de luces alrededor del personaje; `solo=True` ilumina solo a los personajes |
| `tramo`, `niebla` | Dónde empieza la niebla, en cuántos bloques crece y hasta cuánto tapa; color. Sin `niebla` se usa el de la marea |
| `volumen`, `aire` | Densidad y color del aire; cuánto lo encienden las lámparas de la escena |
| `fuentes` | `((u, v),)`: posición en pantalla de un farol o vela que recibe halo y luz propios |
| `follaje`, `haces` | Parte del sol tapada por hojas fuera de cuadro; color y fuerza de los rayos |
| `motas` | Grupo `(texturas, tinte, cantidad[, alza])` de partículas en el aire, o una tupla de grupos. El tinte puede ser una lista de colores; `alza` = bloques mínimos por encima del foco |
| `foco`, `desenfoque` | Punto enfocado (el jugador, si no se dice) y apertura |
| `resplandor`, `sol_angulo` | Cuánto se aclara la niebla hacia el sol; tamaño del sol en grados (más grande, sombra más suave) |
| `saturacion`, `levanta`, `gamma`, `gana`, `vineta`, `brillo` | Color final |

El sol se prueba con rayos: si hay terreno delante del personaje, sube y después cambia de lado. Lo que eligió sale en la línea `K| plano n`. Una luz que quedaría detrás de una pared se acerca sola.

## Reglas por tema

**Luz.** Una principal de lado, un relleno de color y un contraluz solo para personajes. Nunca de frente: aplana las caras. La cara del que actúa va siempre en luz; si queda en sombra, cambia `lado` antes de subir la potencia.

**Niebla en todos los planos.** Tres distancias que se distinguen: primer término, personaje y fondo. En interiores es poca y del color contrario a la luz. No debe tapar un fondo que cuenta algo.

**Fuentes de luz.** Todo lo que brilla en la historia emite de verdad: núcleo claro, borde de color, halo y luz sobre lo que tiene cerca. `K.emisor(plano, objeto, rgb)` convierte un objeto; con `alcance` sirve para rayos verticales, como los de los bloques de nota de la ciudad antigua. `fuentes` hace lo mismo con un farol del terreno. Si el color se pierde en blanco, baja `nucleo` o `fuerza`.

**Rayos de luz.** Solo donde algo a la vista recorta la luz (huecos en el techo de una cueva, copas de árboles) y con el sol de lado o detrás, nunca de frente. Al aire libre no se ponen: en la entrada de la montaña de `ep04-sift` parecían pegados encima (usuario, 2026-12-27). Bajan desde fuera del encuadre durante toda la toma, también con paneo o zoom: nunca se ve dónde empiezan. Solo existen en calidad final, así que se miran en `lamina-final`, no en el borrador.

**Oclusión ambiental.** `materiales()` oscurece los rincones a menos de 0,8 bloques, conservando su color. Las plantas no la llevan: van oscuras abajo y claras arriba.

**Materiales.** Rugosidad y brillo: piel 0,55 y 0,35; armadura 0,3 y 0,7; mobs 0,6 y 0,3; objetos 0,4 y 0,5; bloques 0,82 y 0,22. Las texturas no se tocan. El bisel mide 0,003 bloques, con un solo corte: la arista se ve afilada y solo deja un hilo de luz. No aparece donde dos piezas se juntan.

**Partículas.** Siempre una textura del juego o del mod, plana y mirando a la cámara, y todas con el mismo píxel: 1/64 de bloque, así que una de 8 píxeles mide 0,125. Las blancas y grises se tiñen, como hace el juego.

| Qué | Texturas |
| :-- | :-- |
| Aire de día y de cueva | `glitter_0`, `glitter_1`, `glitter_3` |
| Bosque y magia | Las anteriores y `glow` |
| Interior, polvo, bloque roto | `generic_0` a `generic_7` |
| Música y ritual | `note` |
| Pradera del Sift | `sift_note`, la predominante: esparsa, en los siete pasteles del mod (`mc_sift.NOTAS`) y elevada, no a ras del piso. Solo en la pradera (usuario, 2026-12-24) |
| Fluido del Sift (ichor) | `ichor_soul`, `ichor_splash_0` a `3` e `ichor_bubble`: salen de la superficie con `K.ichor(n)`, también en sencillo (usuario, 2026-12-24) |
| Cualquier otra | Pocas: el usuario pidió bajar la cantidad al ver el render en calidad máxima (2026-12-24) |
| Golpe | `spark_0` a `spark_7` |
| Ichor | `ichor_splash_0` a `ichor_splash_3`, `ichor_bubble` |

`K.burst` reemplaza al `burst` de `mc_particulas` con los mismos argumentos y añade `sprites`. `size` ya no hace falta.

**Color.** AgX se conserva: los colores exactos de líquidos y cielos se calculan con él. Las sombras no llegan a negro puro. Si un amarillo o un cian sale pálido, se corrige en su material y no subiendo la saturación de todo el plano.

**Movimiento.** Con un cuadro cada 2 o 3 s no se pueden medir velocidades ni curvas, así que no hay valores nuevos de movimiento. Lo que sí se ve: el aire nunca está quieto, y por eso las motas flotan despacio en capas. Los tráileres usan *motion blur* (03 0:18, 17 0:10); nosotros no, por la [cadencia](cadencia-variable.md).

## Evitar

- Luz de frente y sombra gris: era el aspecto anterior.
- Bruma pareja por todo el cuadro, o volumen denso con una lámpara fuerte: lava el fondo. En la cueva, 0,022 lo volvió gris y 0,007 funcionó.
- Volumen encendido por una lámpara sin objeto visible: aparece una bola de luz flotando. Se baja `aire` y se pone `fuentes` en el farol real.
- Bisel ancho o de varios cortes: con 0,011 bloques los cubos parecían redondeados (usuario, 2026-12-24).
- Partículas de color liso, cubitos o tamaños de píxel mezclados.
- Motas con un lente largo: salen enormes. Se baja la cantidad o se dejan solo `glitter_0` y `glitter_1`.
- Rayos o faroles de color plano que no iluminan nada.

## Coste

Segundos por cuadro en la PC (RTX 2050), al 50 % y con 48 muestras:

| Cuadro | 24 | 262 | 390 | 740 | 1000 | 1330 | 1680 | 2180 | Suma |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| Antes | 11,1 | 4,2 | 56,3 | 17,7 | 27,4 | 19,4 | 10,3 | 5,2 | 151,6 |
| Después | 17,1 | 7,2 | 60,0 | 23,8 | 33,1 | 25,3 | 16,6 | 8,9 | 192,0 |

Entre 3 y 6 s más por cuadro, un 27 % en total. En Colab no está medido: la prueba de unos 24 cuadros del flujo lo dirá.

Lo más caro fueron las sombras de las luces de los rayos (15 s por cuadro) y los materiales `BLENDED`. Por eso esas luces no proyectan sombra y las motas usan `DITHERED`.
