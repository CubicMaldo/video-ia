# Cosmos (@ahmed_fx3000), plano por plano

- **Video:** `references/02_editorial-collage-rhythm/ahmed-fx3000/raw/01_cosmos-editorial-matchcut_30fps.mp4` · 1916×1078 · 29,97 fps · 26,19 s (útil: 21,7 s). Concepto no oficial para Cosmos.
- **Método (2026-12-31):** 785 cuadros extraídos con ffmpeg y revisados a la vista; tamaños y colores medidos sobre los píxeles; letra cantada transcrita en local. Audio analizado, no escuchado.
- **Cómo leer:** `an` = % del ancho, `al` = % del alto. Donde dice «a ojo», no está medido. «Retiene porque» es mi lectura, no un dato de audiencia.
- **Imágenes:** en `sheets/cosmos_p*.jpg`, solo en este equipo (git las ignora). Son de terceros: referencia interna.

## Qué sostiene la pieza

| Regla | Medida |
| :--- | :--- |
| Material real casi siempre | Fotos, grabados, piel, cielo, ojo, pasto; la interfaz solo en 4 de 21 planos |
| Alterna ráfaga y reposo | Cambios cada 0,07–0,3 s (collage, ojos) y luego esperas de 1,6 s (cursor) y 3,3 s (frase final) |
| Algunas partes van a 15 fps | Collage y píldoras repiten cuadro: da tacto de stop-motion. UI, muro y espiral van fluidos |
| Cada corte hereda una forma | Círculo → pupila → flor; línea → cursor; punta de dedo → luz → iris |
| Claro y oscuro por tramos | Negro (0–3,6), textura (3,6–7,3), noche (7,3–9,5), blanco (9,5–19,6), negro |
| Un ancla fija | «(Cosmos)» arriba al centro, 4,7 an × 1,8 al en `y` 3,9 |
| Pulso | ~127 BPM (0,47 s); 9 de 23 cambios caen a ≤ 0,08 s de un ataque |

**Tipografía:** grotesca neutra para todo (sin identificar con certeza; parece SF Pro o Inter) y monoespaciada en los valores del selector. En la suite: Bricolage Grotesque y JetBrains Mono.

## Planos

### P01 · 0,00 s · dura 0,10 s · portada
![P01](sheets/cosmos_p01_portada.jpg)
- **Composición:** «(Cosmos)» a 94 an sobre blanco roto y una foto de cielo estrellado de 36 an × 66 al delante, tapando el texto.
- **Tipo y color:** negro sobre `#F6F4F7`.
- **Material:** foto de la Vía Láctea → NASA o Wikimedia Commons.
- **Movimiento:** texto y foto se encogen hacia arriba en 2 cuadros y el fondo pasa a negro.
- **Transición:** corte a la «C» gigante.
- **Retiene porque:** el primer cuadro ya tiene imagen y marca; no arranca en blanco.
- **En la suite:** `tl.fromTo(titulo, {scale: 3.8}, {scale: 1, duration: .07})`.
- **No copiar:** el paréntesis como firma de marca.

### P02 · 0,10 s · dura 0,57 s · el logo se arma por piezas
![P02](sheets/cosmos_p02_logo-por-piezas.jpg)
- **Composición:** «C» de 65 al (31 an) → «C» + foto de pasto (hasta 86 an) → «co» + ala de mariposa (78 an; foto 25 an × 45 al).
- **Tipo y color:** blanco `#FFFFFF` sobre `#09070A`.
- **Material:** pasto y ala de mariposa → Wikimedia, Biodiversity Heritage Library.
- **Movimiento:** tres estados de ~0,2 s, sin fundidos; en cada uno la letra cambia de tamaño y la foto ocupa el lugar de la letra que viene.
- **Transición:** corte a la palabra completa.
- **Retiene porque:** el ojo completa la palabra solo y espera la letra siguiente.
- **En la suite:** tres grupos alternados con `tl.set` cada 0,2 s.
- **No copiar:** —

### P03 · 0,67 s · dura 0,30 s · «Cosmos» y el círculo
![P03](sheets/cosmos_p03_wordmark-circulo.jpg)
- **Composición:** palabra a 83 an, centrada; círculo blanco que entra por abajo a la derecha y sube sobre la «s».
- **Tipo y color:** donde el círculo pisa la letra, se invierte.
- **Material:** vector.
- **Movimiento:** la palabra crece un poco; el círculo sube con frenada.
- **Transición:** corte al anillo de puntos.
- **Retiene porque:** la inversión de color es un detalle que se quiere volver a ver.
- **En la suite:** círculo con `mix-blend-mode: difference`.
- **No copiar:** —

### P04 · 0,97 s · dura 0,73 s · anillo de seis puntos
![P04](sheets/cosmos_p04_anillo-seis-puntos.jpg)
- **Composición:** anillo de 16,9 an × 33,3 al; cada punto 5 an.
- **Tipo y color:** blanco sobre `#09070A`.
- **Material:** vector (isotipo).
- **Movimiento:** gira y se asienta; en 1,47–1,60 s un lado se abre y en 1,60 s los puntos se estiran en un barrido desenfocado.
- **Transición:** el barrido lanza las fotos.
- **Retiene porque:** pausa mínima antes de la ráfaga.
- **En la suite:** 6 círculos con `rotation`; salida con `AM.directionalBlur(tl, ".p", 1.6, {from: 0, to: 30})`.
- **No copiar:** el isotipo.

### P05 · 1,70 s · dura 1,87 s · collage en órbita
![P05](sheets/cosmos_p05_collage-orbita.jpg)
- **Composición:** fotos inclinadas que giran en arco, con el centro por debajo del cuadro. La del frente llega a ~40 an × 80 al; las lejanas ~12 an (a ojo).
- **Tipo y color:** sin texto; negro puro detrás.
- **Material:** cola de pez roja, pastel cortado, duna, concha, torso, flor en blanco y negro, hojas, objeto rojo → Met Open Access, Rijksmuseum, Wikimedia, BHL.
- **Movimiento:** rápido (1,70–2,2), casi quieto sobre pez y pastel (2,3–2,9), rápido otra vez (3,0–3,57). A saltos de 2–3 cuadros (19 de 55 repetidos).
- **Transición:** corte seco a las píldoras en 3,57.
- **Retiene porque:** el frenazo en medio deja ver dos imágenes potentes; el resto se intuye.
- **En la suite:** `.card` colocadas en arco con `transform-origin` abajo y `tl.to(rueda, {rotation: 140, ease: "slow(0.4, 0.7)"})`; para el paso a 15 fps, cuantizar el progreso: `p => ease(Math.floor(p*n)/n)`.
- **No copiar:** las fotos.

### P06 · 3,57 s · dura 1,47 s · píldoras sobre texturas
![P06](sheets/cosmos_p06_pildoras.jpg)
- **Composición:** columna de píldoras de 52–60 an × 22–26 al, paso ~35 al; la central es la mayor y las otras ~0,87. Ícono arriba a la izquierda (2,3 an).
- **Tipo y color:** texto `#020305` ≈ 90 px (a ojo) sobre `#FDFBFE`.
- **Material:** tres fondos macro: corteza (3,57), sombra de hojas (4,04), flor rosa (4,57) → Wikimedia, Pexels.
- **Movimiento (medido):** la columna baja un puesto cada ~0,5 s. De cada paso: 57 % del recorrido en el primer salto, 73, 82, 89, 93 y 100 %: curva expo de salida, a 15 fps.
- **Transición:** las manos entran encima.
- **Retiene porque:** cada paso cambia a la vez la palabra central y el fondo.
- **En la suite:** `tl.to(columna, {y: "+=35%", ease: p => AM.ease.expo(Math.floor(p*7)/7), duration: .45})` por paso y `tl.set` del fondo al inicio.
- **No copiar:** los nombres de funciones; con más de 3 cajas se pasa del límite de memoria del piso Anti-Slop.

### P07 · 5,04 s · dura 0,63 s · las dos manos
![P07](sheets/cosmos_p07_manos.jpg)
- **Composición:** manos desde esquinas opuestas; las yemas casi se tocan en el centro, sobre una luz.
- **Tipo y color:** cajas rojas finas, puntos verdes, coordenadas diminutas y curvas punteadas.
- **Material:** manos fotografiadas y recortadas; fondo de rayos en blanco y negro que pasa a partículas → foto propia recortada; fondo generado en EffectCraft.
- **Movimiento:** las manos entran en 0,1 s con fundido; el fondo se expande y en 5,3–5,6 se oscurece a partículas.
- **Transición:** la luz central se convierte en el túnel.
- **Retiene porque:** gesto reconocible (la creación de Adán) más una capa de «visión por computadora».
- **En la suite:** PNG recortados + SVG para cajas y curvas; `AM.trimConnect` para líneas; `starfield` del catálogo como fondo.
- **No copiar:** el gesto como cliché; las coordenadas falsas si la pieza vende datos.

### P08 · 5,67 s · dura 0,27 s · túnel e iris de luz
![P08](sheets/cosmos_p08_tunel-iris.jpg)
- **Composición:** centrada; un punto de luz en 50/50.
- **Tipo y color:** violeta, ámbar y un destello casi blanco (5,84).
- **Material:** nebulosa → NASA (dominio público).
- **Movimiento:** empuje hacia dentro con rayos; 8 cuadros en total.
- **Transición:** el aro de luz encaja con el iris.
- **Retiene porque:** el destello oculta el corte.
- **En la suite:** `scale` 1 → 3 con `AM.directionalBlur` y un `div` crema a opacidad 1 durante 2 cuadros.
- **No copiar:** destellos repetidos: molestan y pueden afectar a personas fotosensibles.

### P09 · 5,94 s · dura 0,40 s · tres ojos
![P09](sheets/cosmos_p09_ojos.jpg)
- **Composición:** ojo a sangre, pupila siempre en el mismo sitio, casi al centro.
- **Tipo y color:** microtexto vertical a la izquierda; iris azul gris, verde y café.
- **Material:** macros de ojo → Wikimedia Commons con licencia revisada.
- **Movimiento:** cortes secos: azul 0,20 s, verde 0,13 s, café 0,07 s: cada uno más corto.
- **Transición:** corte a las piernas.
- **Retiene porque:** la pupila fija hace de eje y el cambio de color se percibe al instante.
- **En la suite:** 3 imágenes alineadas por pupila, `tl.set` a 5,94 / 6,14 / 6,27.
- **No copiar:** ojos de personas identificables.

### P10 · 6,34 s · dura 0,27 s · piernas corriendo
![P10](sheets/cosmos_p10_piernas.jpg)
- **Composición:** piernas a la izquierda, pasto en fuga a la derecha.
- **Tipo y color:** luz natural lavada.
- **Material:** video real a ras de suelo → Pexels video o grabación propia.
- **Movimiento:** cámara que corre, con desenfoque real.
- **Transición:** corte a la flor.
- **Retiene porque:** es el único movimiento de cuerpo entero; despierta en mitad de las imágenes quietas.
- **En la suite:** `<video muted>` de 0,3 s.
- **No copiar:** —

### P11 · 6,61 s · dura 0,70 s · la flor
![P11](sheets/cosmos_p11_flor.jpg)
- **Composición:** pensamiento azul a sangre; el corazón naranja baja desde arriba hasta el centro.
- **Tipo y color:** azul, negro y naranja.
- **Material:** lámina botánica impresa con grano → BHL o Rijksmuseum.
- **Movimiento:** giro y acercamiento continuos; termina centrada.
- **Transición:** corte a negro (7,31).
- **Retiene porque:** la mancha negra crece hasta llevarse el cuadro.
- **En la suite:** `tl.fromTo(flor, {rotation: -18, scale: 1.25, y: "-20%"}, {rotation: 0, scale: 1, y: 0, duration: .7})`.
- **No copiar:** —

### P12 · 7,31 s · dura 1,60 s · un cursor en la noche
![P12](sheets/cosmos_p12_cursor-cielo.jpg)
- **Composición:** barra vertical blanca de 2,5 an × 74 al en el centro.
- **Tipo y color:** cielo `#071C49` arriba, horizonte claro.
- **Material:** foto nocturna con nubes → NASA, Wikimedia.
- **Movimiento:** 0,17 s de negro total; el cursor aparece (7,47) y el cielo sube de brillo en ~1 s; parpadeo apagado 8,04–8,30.
- **Transición:** el cursor empieza a escribir.
- **Retiene porque:** silencio visual tras la ráfaga y la promesa de que algo se va a escribir.
- **En la suite:** `div` + `tl.set` para el parpadeo; `opacity` del cielo con `sine.in`.
- **No copiar:** —

### P13 · 8,91 s · dura 0,57 s · letras gigantes
![P13](sheets/cosmos_p13_tecleo-gigante.jpg)
- **Composición:** «M» con el alto del cursor (74 al); luego la palabra no cabe (88 an) y se ve «oodb».
- **Tipo y color:** blanco.
- **Material:** texto sobre la misma foto.
- **Movimiento:** ~10 letras por segundo; el texto corre a la izquierda para que el cursor quede a la derecha.
- **Transición:** corte al buscador, con el mismo texto a tamaño real (match cut).
- **Retiene porque:** la palabra no cabe y hay que adivinarla; el corte la resuelve.
- **En la suite:** `AM.typeCaret(tl, "#gigante", "Moodb", 8.9, {cps: 10, keep: true})` con `x` animada, y `tl.set` al buscador en 9,48.
- **No copiar:** —

### P14 · 9,48 s · dura 0,90 s · el buscador real
![P14](sheets/cosmos_p14_buscador.jpg)
- **Composición:** buscador y muestras de color: 51,6 an × 23,8 al, centrados; lema de 15 an al pie (`y` 97); ícono arriba a la izquierda.
- **Tipo y color:** texto pequeño oscuro sobre `#FFFFFF`; muestras con su código hex.
- **Material:** UI reconstruida.
- **Movimiento:** se teclea «Moodbl», se corrige y termina en «Moodboard» (ritmo humano, sin medir).
- **Transición:** corte seco al muro.
- **Retiene porque:** salta de texto enorme a minúsculo, y la errata corregida parece humana.
- **En la suite:** HTML del buscador + dos `tl.set` para la errata.
- **No copiar:** el lema de Cosmos; texto de 1,7 al es ilegible en un teléfono.

### P15 · 10,38 s · dura 1,23 s · muro de referencias
![P15](sheets/cosmos_p15_muro.jpg)
- **Composición:** unas 9 columnas (a ojo) de piezas de alturas distintas, a sangre.
- **Tipo y color:** los de cada pieza, sobre `#FEFCFD`.
- **Material:** ~60 carteles, empaques, fotos y logos de terceros → obras CC0 (Met, Rijksmuseum, LoC) y piezas propias.
- **Movimiento:** cada columna se desplaza a su ritmo y la rejilla se asienta.
- **Transición:** las piezas se juntan y forman la espiral.
- **Retiene porque:** hay demasiado para verlo en una pasada.
- **En la suite:** columnas CSS con `AM.parallaxLayer` de distinta `depth` y signo.
- **No copiar:** marcas ajenas (adidas y otras).

### P16 · 11,61 s · dura 0,70 s · espiral
![P16](sheets/cosmos_p16_espiral.jpg)
- **Composición:** anillo abierto en «C» de ~50 an × 93 al; piezas más chicas hacia un extremo.
- **Tipo y color:** blanco detrás.
- **Material:** las mismas piezas del muro.
- **Movimiento:** colapso en 3 cuadros (11,61–11,68) y giro.
- **Transición:** cada tramo se resume en un círculo de color.
- **Retiene porque:** el muro entero se vuelve la inicial de la marca.
- **En la suite:** posiciones `x = r·cos(a)`, `y = r·sin(a)`, `scale` según `a`; `tl.to` de cada pieza desde su celda.
- **No copiar:** —

### P17 · 12,31 s · dura 0,93 s · ocho círculos
![P17](sheets/cosmos_p17_circulos-color.jpg)
- **Composición:** anillo de 42 an × 75 al; cada círculo 9,2 an.
- **Tipo y color:** `#E4AF47` `#965B33` `#961140` `#BE68C9` `#6842EF` `#4D96F4` `#7CD6CD` `#85BA86` sobre blanco.
- **Material:** vector.
- **Movimiento:** giro lento y continuo.
- **Transición:** un cuadro en blanco (13,21) y entra el selector.
- **Retiene porque:** descanso limpio tras el muro saturado.
- **En la suite:** 8 `div` + `rotation`, `ease: "none"`.
- **No copiar:** la paleta completa como identidad.

### P18 · 13,25 s · dura 1,20 s · selector de color
![P18](sheets/cosmos_p18_selector.jpg)
- **Composición:** tarjeta centrada ~60 an × 79 al con buscador encima.
- **Tipo y color:** fondo `#F1EFF2`; valores en monoespaciada; botón negro «Add».
- **Material:** UI reconstruida.
- **Movimiento:** acercamiento lento; el punto se arrastra y el color cambia de `#6D2DAE` a `#2B3FC3` con los números al día.
- **Transición:** la tarjeta se corre a la izquierda y entra el panel de la derecha.
- **Retiene porque:** se ve la causa (arrastre) y cada número responde.
- **En la suite:** `hue` interpolado y `onUpdate` que escribe el hex; `AM.cameraMove` para el acercamiento.
- **No copiar:** —

### P19 · 14,45 s · dura 1,80 s · el color cambia el tablero
![P19](sheets/cosmos_p19_pantalla-partida.jpg)
- **Composición:** mitad selector ampliado y mitad collage; la división entra desde `x` 67,7 y queda en 49,9.
- **Tipo y color:** azul `#3359C8` (0,37 s), verde `#29472F` (0,30 s), crema `#C7C49B` (1,13 s).
- **Material:** 4–5 imágenes por color → colecciones CC0 filtradas por tono.
- **Movimiento:** corte seco por color; la división se desliza en 0,2 s.
- **Transición:** corte al lienzo claro.
- **Retiene porque:** es la demostración del producto: muevo un control y cambia todo.
- **En la suite:** dos mitades; `tl.set` del tablero por color; `comparison-split` del catálogo como base.
- **No copiar:** el morado como acento; aquí solo es una posición del selector.

### P20 · 16,25 s · dura 3,34 s · frase sobre lienzo editorial
![P20](sheets/cosmos_p20_frase-editorial.jpg)
- **Composición:** frase centrada de 34 an; fotos pequeñas (5–17 an, a ojo) repartidas, con el centro libre.
- **Tipo y color:** gris oscuro ≈ 44 px sobre `#F4F2F5`.
- **Material:** fotos y láminas en blanco y negro o apagadas.
- **Movimiento:** «A space for the creatively curious.» aparece palabra a palabra (16,25–16,65); en 17,92–17,99 un barrido lateral rápido trae otra rejilla y «A universe of inspiration.»; deriva lenta y en 19,5 la rejilla empieza a contraerse.
- **Transición:** corte a negro (19,59).
- **Retiene porque:** reposo largo, una sola frase y mucho vacío.
- **En la suite:** `AM.sayWords` o `AM.blurWords(..., {stagger: .09, y: 0})`; `AM.parallaxLayer` en las fotos y `AM.cameraWhip` para el cambio de rejilla.
- **No copiar:** las dos frases.

### P21 · 19,59 s · dura 6,60 s · cierre
![P21](sheets/cosmos_p21_cierre.jpg)
- **Composición:** anillo de 6 puntos, de 15,6 an a 12 an.
- **Tipo y color:** `#000000` y blanco.
- **Material:** isotipo.
- **Movimiento:** gira y se encoge frenando; a partir de 21,69 solo negro.
- **Transición:** fin.
- **Retiene porque:** cierra la forma con la que abrió.
- **En la suite:** igual que P04 con `ease: "power3.out"`.
- **No copiar:** los 4,5 s de negro.

## Música

`Zak Azoury • Circe` (según `STYLE.md`), cantada desde el segundo 8: «The night is young / honey dripping / crimson wine / your senses dull / inhibitions high / and decline». «night» (8,32) cae con el cielo y «wine» (13,28) con el selector. No se reutiliza: tiene derechos.

## Diferencias con `STYLE.md` y `beats.csv`

- Faltan cinco momentos: manos con cajas (P07), túnel (P08), piernas (P10), flor (P11) y espiral (P16).
- El anillo tiene **seis** puntos, no siete.
- La pieza no abre en el pasto: el cuadro 1 es «(Cosmos)» con la foto del cielo.
- El lienzo editorial va después de la pantalla partida; el muro denso va antes de los círculos.
- El paralaje del collage no es suave: es una órbita con aceleración, frenazo y aceleración, en parte a 15 fps.

## Sin medir

El recorrido exacto de cada foto en P05 y P15, el tamaño del iris en P09 y los efectos de sonido separados de la música.
