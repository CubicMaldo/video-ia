# EthKit (@eth.motion), plano por plano

- **Video:** `references/01_ui-motion-60fps/ethmotion/raw/02_ethkit-ae-toolkit-ui_60fps.mp4` · 1916×1078 · 60 fps · 16,60 s · 0 cortes. Anuncio de su propio panel gratuito para After Effects.
- **Método (2026-12-31):** 996 cuadros extraídos con ffmpeg y revisados en tiras; tamaños, colores y la curva del cursor medidos sobre los píxeles; audio analizado, no escuchado.
- **Cómo leer:** `an` = % del ancho del cuadro, `al` = % del alto. Las curvas con cifras están medidas; donde dice «a ojo», no. «Retiene porque» es mi lectura, no un dato de audiencia.
- **Imágenes:** en `sheets/ethkit_p*.jpg`, solo en este equipo (git las ignora). Son de terceros: referencia interna, nunca material de un video.

## Qué sostiene la pieza

| Regla | Medida |
| :--- | :--- |
| Cada plano enseña una función haciéndola | La curva se arrastra, las tarjetas de texto se animan dentro de la tarjeta, el subtítulo avanza palabra a palabra |
| Un punto azul hace de hilo | Abre (0,00), orbita el panel, reaparece en 10,97 como semilla de los azulejos y en 14,10 como el logo |
| La píldora negra abre y cierra | Nace como isla en 0,05 y vuelve como botón `ethkit.co` en 14,10 |
| Titular que entra palabra a palabra | ≈ 0,1 s por palabra; queda quieto 1,2–1,8 s |
| Claro, una isla oscura, claro | Solo 9,0–10,97 es oscuro: el contraste marca la cuarta función |
| Dos colores y grises | Gris `#EFEFEF`, tinta `#2A3539`–`#333335`, azul `#7DAECA`; oscuro `#1B1F22` |
| Quieto solo al final | Ningún tramo sin movimiento antes de 15,25; luego 1,35 s congelado |
| Pulso | ~96 BPM (0,62 s); 6 de 8 cambios caen a ≤ 0,08 s de un ataque, pero al azar saldría 56 %: indicio débil |

**Tipografía:** grotesca de puntas redondeadas (a ojo, parece SF Pro Rounded; sin superponer). La suite no trae redondeada: usar Bricolage Grotesque y no añadir una tercera fuente. Cuerpos estimados en 1920×1080: titular ≈ 128 px con interlínea ≈ 0,97; «Titles that» ≈ 170 px; subtítulo de cierre ≈ 46 px.

## Planos

### P01 · 0,00 s · dura 1,20 s · el punto y la isla
![P01](sheets/ethkit_p01_pildora-isla.jpg)
- **Composición:** píldora negra centrada: 12,8 an (0,10) → 26 an × 18 al (0,90); un punto azul la rodea por la derecha.
- **Tipo y color:** «ethkit» blanco sobre `#1D2024`; fondo `#EFEFEF`.
- **Material:** vector, con sombra larga y suave hacia abajo a la izquierda (a ojo).
- **Movimiento (medido):** ancho 12,8 (0,10) · 19,4 (0,30) · 23,6 (0,50) · 25,2 (0,70) · 26,0 (0,90): curva de salida. El nombre se escribe 0,20–0,50. El punto deja estela y frena sobre la píldora.
- **Salida:** la píldora crece en alto (1,00–1,30) y se vuelve el panel.
- **Retiene porque:** es una forma conocida (la isla del teléfono) haciendo algo que no toca.
- **En la suite:** `AM.sharedMorph(tl, "#isla", "#panel", 1.0, {duration: .4})`; punto con `AM.cursorArc` y estela con `AM.directionalBlur`.
- **No copiar:** el cuadro 1 casi vacío (solo el punto); en feed conviene que ya se lea algo.

### P02 · 1,20 s · dura 2,20 s · panel 3D y titular
![P02](sheets/ethkit_p02_panel-titular.jpg)
- **Composición:** titular en tres líneas a la izquierda (`x` 8–43, `y` 29–62); panel claro inclinado a la derecha (`x` 47–82), panel oscuro detrás y un botón suelto «Precomp» delante.
- **Tipo y color:** «One panel. / Everything / you repeat.» en `#333335`.
- **Material:** dos capturas del panel en planos distintos; la de atrás más desenfocada. → Equivalente: capturas propias del producto en 3 capas de profundidad.
- **Movimiento:** el panel gira en 3D y se llena por bloques (1,30–1,90); palabras en 1,40 · 1,60 · 1,70 · 1,80 · 1,90; después deriva lenta.
- **Salida:** 3,27–3,43, el titular sale por la izquierda y un fogonazo blanco borra los paneles.
- **Retiene porque:** el botón ampliado delante dice «esto se toca».
- **En la suite:** `.am-persp` con `rotationY` ≈ -18° (a ojo); `AM.rackFocus` en la capa trasera; `AM.sayWords` para el titular.
- **No copiar:** el texto del panel, ilegible en un teléfono; solo vale como textura.

### P03 · 3,43 s · dura 2,75 s · la curva que se arrastra
![P03](sheets/ethkit_p03_curva-bezier.jpg)
- **Composición:** tarjeta ~50 an × 73 al a la izquierda (`x` 11–61); tres líneas a la derecha, 31,6 an × 41 al (`x` 65–97).
- **Tipo y color:** «Shape it. / Save it.» en tinta y «Apply it.» en azul `#81AFCD`.
- **Material:** UI reconstruida: tarjeta blanca, gráfica, dos botones.
- **Movimiento (medido):** la tarjeta entra 3,43–3,65; «Fast in» se escribe 3,60–3,90; el cursor llega al tirador hacia 4,3 y lo arrastra 4,70–5,50. Punta del cursor en `y`: 38,7 · 40,5 · 44,9 · 55,9 · 65,2 · 68,4 · 69,6 (cada ~0,13 s): curva en S, lenta–rápida–lenta. La línea se redibuja en vivo.
- **Salida:** 5,70–6,20 todo se encoge y se lava a blanco.
- **Retiene porque:** causa y efecto en el mismo cuadro, y el texto va diciendo los tres pasos.
- **En la suite:** `path` SVG cuyo `d` se calcula en `onUpdate` desde el tirador; `AM.cursorArc` + `ease: "power2.inOut"` de 0,8 s.
- **No copiar:** la etiqueta sigue diciendo «Fast in» cuando la curva ya es en S; el botón dice «Apply?» y nunca se pulsa; al entrar, los botones se salen de la tarjeta.

### P04 · 6,23 s · dura 1,05 s · «Titles that move nicely»
![P04](sheets/ethkit_p04_titles-that-move.jpg)
- **Composición:** dos líneas centradas, 50 an × 34 al.
- **Tipo y color:** tinta `#2A3539` y «nicely» en azul.
- **Material:** trama de puntos azules y mancha suave detrás.
- **Movimiento:** palabras en 6,23 · 6,30 · 6,42 · 6,50, cada una desde un desfase vertical distinto y entramada antes de enfocarse; quieto 6,6–7,2.
- **Salida:** la rejilla de abajo lo empuja (7,20–7,45).
- **Retiene porque:** el plano demuestra lo que dice.
- **En la suite:** `AM.blurWords` con `y` alterno; trama con `radial-gradient` repetido y máscara.
- **No copiar:** la mancha suave de fondo es un halo (vetado por el piso Anti-Slop).

### P05 · 7,28 s · dura 1,72 s · «a lot of them…»
![P05](sheets/ethkit_p05_rejilla-presets.jpg)
- **Composición:** rejilla 3 × 3 (70 an, luego 78 an); título pequeño arriba, `y` 9–28.
- **Tipo y color:** «a lot / of them...» tinta y azul.
- **Material:** tarjetas con nombre de preset y muestra «Hello».
- **Movimiento:** sube desde abajo (7,20–7,50); cada tarjeta reproduce su propio preset; 8,15–8,35 la rejilla se inclina en 3D y tapa el título.
- **Salida:** 8,60–9,20, una mancha de píxeles gruesos nace en la tarjeta central y crece hasta ser el fondo oscuro.
- **Retiene porque:** nueve animaciones pequeñas a la vez piden mirar más de una vez.
- **En la suite:** rejilla CSS con un `tl` por tarjeta; `rotationX`/`rotationY` en el contenedor; la mancha con un `canvas` dibujado a baja resolución (`image-rendering: pixelated`).
- **No copiar:** nueve cosas moviéndose a la vez; en una venta, máximo tres.

### P06 · 9,00 s · dura 1,97 s · subtítulos en oscuro
![P06](sheets/ethkit_p06_captions-oscuro.jpg)
- **Composición:** titular y ficha `Launch.srt` a la izquierda (26–34 an); visor 54 an × 56 al y línea de tiempo 59 an × 18 al a la derecha.
- **Tipo y color:** blanco sobre `#1B1F22`; palabra activa sobre azul.
- **Material:** UI reconstruida.
- **Movimiento:** «Captions» 9,30, «in seconds.» 9,60–9,80; el resaltado salta de palabra en palabra, el cabezal avanza; 10,20–10,90 la cámara corre todo hacia la derecha.
- **Salida:** 10,87–11,10 desenfoque y fundido de oscuro a claro; queda un punto azul en el centro.
- **Retiene porque:** el único plano oscuro se siente como otro lugar, y el resaltado marca un compás.
- **En la suite:** `AM.typeCaret` no; resaltado con `tl.set` por palabra y un `div` que viaja (`AM.pillSwap` de base); `AM.cameraMove` en `x`.
- **No copiar:** la frase del visor sale cortada por los dos lados («uilt by an editor for edito»): es un fallo.

### P07 · 10,97 s · dura 1,43 s · los azulejos
![P07](sheets/ethkit_p07_azulejos.jpg)
- **Composición:** rejilla 4 × 4 centrada arriba; frase de 53 an × 4,6 al en `y` 77.
- **Tipo y color:** «Everything, in one place.» `#1F1F21`; azulejos `#7EB0CD`.
- **Material:** cuadrados redondeados.
- **Movimiento:** brotan uno a uno desde el punto (11,00–11,75); la frase se escribe a la vez (11,00–11,65); quieta 0,4 s.
- **Salida:** la rejilla sube y se apaga (12,10–12,40).
- **Retiene porque:** se ve cómo se llena y da ganas de ver el último hueco cubierto.
- **En la suite:** `tl.from(azulejos, {scale: 0, x: …, y: …, stagger: .045, ease: AM.ease.expo})` desde el centro.
- **No copiar:** azulejos vacíos: no dicen qué hay en ese «lugar».

### P08 · 12,40 s · dura 1,70 s · «And so much more.»
![P08](sheets/ethkit_p08_anillo-mas.jpg)
- **Composición:** frase arriba (63,5 an, `y` 12–20); anillo de 8 tarjetas con ícono y nombre, ~44 an (con sombra) en `y` 25–95.
- **Tipo y color:** tinta `#1D2325` sobre gris; tarjetas blancas.
- **Material:** UI.
- **Movimiento:** palabras 12,40–12,80; el anillo brota del centro (12,40–13,20) y no deja de girar.
- **Salida:** 14,00–14,10 las tarjetas se apagan y el centro cae en una línea vertical oscura que se vuelve el botón.
- **Retiene porque:** el giro continuo evita que la enumeración se vea como lista.
- **En la suite:** posiciones polares + `rotation` del contenedor con `ease: "none"` y contra-rotación en cada tarjeta.
- **No copiar:** —

### P09 · 14,10 s · dura 2,50 s · cierre
![P09](sheets/ethkit_p09_cierre.jpg)
- **Composición:** columna centrada: ícono 13,9 an × 22 al (`y` 20–42), nombre 20 an (`y` 44–55), lema 28 an (`y` 60), botón 14,4 an × 9,8 al (`y` 66–76).
- **Tipo y color:** ícono `#6A96AF`, tinta `#2E3336`, lema gris `#7C8183`, botón `#242E34` con texto blanco.
- **Material:** vector con sombra larga.
- **Movimiento:** ícono, letras inclinadas y botón llegan a la vez (14,10–14,75); el botón nace de la línea y se estira a píldora. Quieto desde 15,25; la música acaba hacia 15,5.
- **Salida:** fin.
- **Retiene porque:** no retiene; es la firma y la acción.
- **En la suite:** `tl.from` por letra con `rotation` y `y`; `AM.sharedMorph` línea → píldora.
- **No copiar:** 1,3 s de imagen congelada sin sonido.

## Diferencias con `STYLE.md` y `beats.csv`

- El cierre **no** colapsa a una isla ni enlaza en bucle: queda quieto hasta el final. La isla es la apertura.
- El cambio a oscuro no es un corte: es la mancha de píxeles (8,60–9,20).
- Falta en la tabla el punto azul como hilo, que es lo que une toda la pieza.
- El fondo no es blanco puro: es `#EFEFEF`.

## Sin medir

El ángulo real del panel 3D, la sombra, los efectos de sonido separados de la música y la fuente por superposición.
