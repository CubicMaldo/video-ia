# Spec ad ElevenLabs (@bezier_lab), plano por plano

- **Video:** `references/01_ui-motion-60fps/bezier-lab/raw/01_elevenlabs-voice-morph_60fps.mp4` · **1916×1078** · 60 fps · 20,01 s · ningún salto duro. Pieza no oficial, firmada «ElevenLabs × Bézier». 177 K vistas y 1 925 compartidos (`reels.csv`).
- **Método (2026-12-31):** 1 200 cuadros extraídos con ffmpeg y revisados en tiras (cada 0,1 s; las transiciones cada 0,03–0,07 s); tamaños, colores y radios medidos sobre los píxeles; audio analizado y transcrito en local, no escuchado.
- **Cómo leer:** `an` = % del ancho, `al` = % del alto. «A ojo» = sin medir. «Retiene porque» es mi lectura, no un dato de audiencia.
- **Imágenes:** en `sheets/elevenlabs_p*.jpg`, solo en este equipo (git las ignora). Son de terceros: referencia interna, nunca material de un video.

## Qué sostiene la pieza

| Regla | Medida |
| :--- | :--- |
| **Un solo objeto pasa por todo** | onda → punto blanco → punto azul de «Wait.» → la «o» → esfera azul → esfera roja → punto de «Go.» → «O» de «GO!» → cinta → onda → cursor → onda → pausa `II` → logo |
| **La escena nueva nace de ese objeto** | Aperturas circulares desde el punto, la «o» o el cursor, de 0,2 a 0,45 s. La primera: radio de 5 a 54 an en 0,35 s, acelera y frena (`power2.inOut`) |
| La palabra actúa lo que dice | «Slower.» se estira de 65 a 79 an; «Closer.» se acerca de 67 a 75 an; «Go.» nace diminuto en el susurro; «GO!» llena 51 al |
| Texto muy corto y enorme | 1 o 2 palabras; 18 a 51 al de alto (la firma final, 9) |
| La voz dice las palabras, después de la imagen | «Wait» 0,48 · «slower» 1,84 · «closer» 3,36 · «plus près» 5,6 · «Go» 8,48, 9,84 y 11,12 · «Eleven labs» 17,76. Llega de 0,1 a 0,75 s después de que empieza el cambio. Los tiempos de la transcripción son aproximados |
| Cada idioma o tono cambia todo a la vez | Color de fondo, tipografía y forma: azul y sans, naranja y serif, rojo y japonés; blanco y negro, serif morada, rojo pleno |
| Quieto casi nunca | Solo 14,53–14,88 y desde 19,37 hasta el final |
| Sonido y corte | 7 de 15 cambios a ≤ 0,08 s de un ataque; al azar saldría 38 %: sin indicio claro. Las aperturas de 0,43, 3,17, 9,12 y 10,72 sí caen encima |

**Tipografía** (a ojo, sin superponer): sans grotesca con la «l» de cola curva en «Wait.», «Slower.», «Closer.» y «Go.»; serif itálica en «Plus près.», «Go?» y «Hear»; monoespaciada en las etiquetas `[whispers]`, `[curious]`, `[shouts]`. En la suite: Bricolage Grotesque.
**Color (medido):** blanco `#FAF6F7`, negro `#0A080B`, azul `#0E3B87`–`#4FABE4`, naranja `#A42D0F`, rojo `#BE1709`–`#E93008`, morado `#804FCF`, cursor `#EC342D`.

## Planos

### P01 · 0,00 s · dura 0,40 s · la onda
![P01](sheets/elevenlabs_p01_onda.jpg)
- **Composición:** onda de líneas verticales a todo el ancho (100 an × 76 al en el cuadro 1).
- **Tipo y color:** gris y blanco sobre negro; sin texto.
- **Material:** onda con volumen y desenfoque en las puntas.
- **Movimiento:** ya en marcha en el cuadro 1; se encoge hacia el centro (46 an en 0,40) y deja un punto blanco.
- **Salida:** ese punto es el círculo que abre la escena siguiente.
- **Retiene porque:** empieza a mitad de un sonido; dice «voz» sin una palabra.
- **En la suite:** `AM.waveform` con unas 80 barras + `scaleX` hacia el centro; punto como `div` redondo.
- **No copiar:** —

### P02 · 0,40 s · dura 0,87 s · «Wait.»
![P02](sheets/elevenlabs_p02_wait.jpg)
- **Composición:** una palabra centrada, 46 an × 28 al; el punto final es una esfera azul de 3,4 an.
- **Tipo y color:** casi negro sobre `#FAF6F7`.
- **Material:** texto y esfera.
- **Movimiento:** el círculo blanco crece (0,38–0,72); el punto azul aparece primero (0,48) y las letras se oscurecen de izquierda a derecha (0,48–0,75). Se sostiene hasta 1,25.
- **Salida:** 1,25–1,45, las letras se apagan; el punto se queda y se desliza a la izquierda.
- **Retiene porque:** una orden de una palabra, y un punto azul que no es un punto normal.
- **En la suite:** `tl.fromTo(capa, {clipPath: "circle(3% at 50% 50%)"}, {clipPath: "circle(75% at 50% 50%)", duration: 0.35, ease: "power2.inOut"})`.
- **No copiar:** —

### P03 · 1,27 s · dura 1,63 s · «Slower.»
![P03](sheets/elevenlabs_p03_slower.jpg)
- **Composición:** una palabra centrada, 65 an que crecen a 79.
- **Tipo y color:** negro sobre blanco.
- **Material:** texto; la «o» es el punto de antes, con una estela degradada hacia la izquierda.
- **Movimiento:** «Sl» entra en 1,40 y «wer.» detrás (1,48–1,65); la esfera se abre en aro y se vuelve la «o» (1,50–1,75); la palabra se estira de forma pareja, unos 2 an cada 0,1 s (1,80–2,60), con la estela puesta. En 2,77 renace un punto azul dentro de la «o» y la llena.
- **Salida:** las letras empiezan a voltearse.
- **Retiene porque:** se ve lo lento mientras se oye.
- **En la suite:** un `span` por letra con `x` lineal; estela = píldora con `linear-gradient` que escala en `x`.
- **No copiar:** —

### P04 · 2,90 s · dura 1,27 s · «Closer.»
![P04](sheets/elevenlabs_p04_closer.jpg)
- **Composición:** 67 an × 30 al; la «o» azul mide unos 13 an.
- **Tipo y color:** blanco sobre negro.
- **Material:** texto y esfera.
- **Movimiento:** las letras voltean en vertical y cambian de «Slower» a «Closer» (2,90–3,25); un círculo negro crece desde la «o» (3,15–3,50) y el texto se invierte justo en el borde; luego acercamiento que frena: 67 → 75 an (3,60–4,13). Al fondo aparecen manchas azules tenues.
- **Salida:** desenfoque.
- **Retiene porque:** cambia la polaridad sin corte y sin mover la «o».
- **En la suite:** `rotationX` por letra + `clipPath` circular centrado en la «o» + `tl.to(palabra, {scale: 1.11, ease: "power2.out"})`.
- **No copiar:** —

### P05 · 4,17 s · dura 1,20 s · la esfera y el selector
![P05](sheets/elevenlabs_p05_esfera-selector.jpg)
- **Composición:** esfera de unos 33 an arriba del centro; fila English · Français · 日本語 en el cuarto inferior.
- **Tipo y color:** rótulos de unos 2 al (a ojo); píldora elegida negra; fondo blanco azulado.
- **Material:** esfera con malla de puntos, líneas de onda detrás, cursor.
- **Movimiento:** la «o» crece a esfera mientras el texto se desenfoca y el fondo aclara (4,17–4,45); la píldora y los rótulos entran (4,55–5,00); el cursor llega desde abajo (4,90) y va hacia «Français»; la esfera sube unos 6 al sin parar.
- **Salida:** clic.
- **Retiene porque:** por primera vez hay algo que tocar.
- **En la suite:** `AM.rackFocus` + `AM.cursorArc` + `AM.segSwitch`.
- **No copiar:** rótulos de 2 al: ilegibles en teléfono.

### P06 · 5,37 s · dura 1,36 s · «Plus près.»
![P06](sheets/elevenlabs_p06_plus-pres.jpg)
- **Composición:** frase centrada, 61 an; el selector sigue en su sitio.
- **Tipo y color:** serif itálica blanca sobre naranja con líneas de nivel finas.
- **Material:** degradado y líneas en movimiento.
- **Movimiento:** un círculo naranja nace dentro de la esfera y la desborda (5,38–5,85); la píldora corre a «Français» y se vuelve blanca; la frase aparece (5,55–6,00); las líneas siguen fluyendo.
- **Salida:** el naranja se recoge.
- **Retiene porque:** el clic cambió idioma, letra y color a la vez.
- **En la suite:** la misma apertura circular desde la posición de la esfera + `AM.segSwitch`.
- **No copiar:** —

### P07 · 6,73 s · dura 1,29 s · «もっと近く»
![P07](sheets/elevenlabs_p07_japones.jpg)
- **Composición:** texto 65 an × 22 al cruzado sobre una esfera roja de unos 37 an.
- **Tipo y color:** blanco dentro de la esfera y negro fuera, en la misma letra.
- **Material:** esfera y texto.
- **Movimiento:** el fondo naranja se cierra hasta ser la esfera (6,73–7,20); los caracteres entran muy separados y pequeños y se juntan creciendo (6,85–7,15); la píldora pasa a 日本語; la esfera se sigue encogiendo (37 → 31 an).
- **Salida:** los caracteres se meten en la esfera (7,90–8,05).
- **Retiene porque:** la inversión parcial obliga a mirar.
- **En la suite:** `mix-blend-mode: difference`, o dos copias del texto con la de arriba recortada por `clipPath` circular; `letterSpacing` de ancho a normal.
- **No copiar:** —

### P08 · 8,02 s · dura 1,08 s · «Go.» `[whispers]`
![P08](sheets/elevenlabs_p08_go-whispers.jpg)
- **Composición:** palabra centrada; etiqueta con mini ondas debajo.
- **Tipo y color:** blanco sobre `#060A0D`; punto rojo de 3,7 an.
- **Material:** dos cintas de líneas muy tenues y ondas pequeñas.
- **Movimiento:** círculo negro desde la esfera (8,05–8,25); la esfera se hace punto; «Go» sale de él, pequeño y con estela lateral, y crece hasta 24 an de ancho frenando (8,25–9,00).
- **Salida:** anillos desde el punto.
- **Retiene porque:** tras tanto color, silencio visual: hay que acercarse.
- **En la suite:** `tl.fromTo(go, {scale: 0.1}, {scale: 1, ease: AM.ease.expo})` con origen en el punto; etiqueta + `AM.waveform`.
- **No copiar:** etiqueta de unos 2 al (a ojo).

### P09 · 9,10 s · dura 1,60 s · «Go?» `[curious]`
![P09](sheets/elevenlabs_p09_go-curious.jpg)
- **Composición:** 62 an con el signo; 49 al la palabra.
- **Tipo y color:** serif itálica negra sobre blanco; signo y etiqueta morados.
- **Material:** anillos planos de tres tonos y un signo de interrogación como tubo 3D.
- **Movimiento:** tres anillos morados salen del punto (9,10–9,50) y lo que dejan dentro es el fondo nuevo; al pasar el borde, «Go» cambia de sans a serif; el «?» se dibuja desde el punto hacia arriba (9,45–9,95). Sostiene hasta 10,7.
- **Salida:** círculo rojo desde el punto.
- **Retiene porque:** la misma palabra, otra intención, y la letra lo cuenta.
- **En la suite:** 3 círculos que escalan; cambio de fuente con dos copias y `clipPath`; `path` SVG con `stroke-dashoffset`.
- **No copiar:** el morado (vetado por el piso Anti-Slop).

### P10 · 10,70 s · dura 1,00 s · «GO!» `[shouts]`
![P10](sheets/elevenlabs_p10_go-shouts.jpg)
- **Composición:** 50 an × 51 al, centrado.
- **Tipo y color:** sans muy pesada blanca sobre rojo.
- **Material:** círculos y cuadrados de línea fina detrás.
- **Movimiento:** el círculo rojo crece desde el punto (10,70–11,05); las letras pasan a mayúsculas pesadas dentro de él; el «?» se endereza en «!»; las líneas irradian mientras se sostiene.
- **Salida:** un punto negro nace dentro de la «O».
- **Retiene porque:** es el pico: el más grande, el más saturado.
- **En la suite:** apertura circular + `AM.directionalBlur` corto en la entrada de la palabra.
- **No copiar:** el resplandor radial.

### P11 · 11,70 s · dura 1,45 s · la «O» se vuelve cinta
![P11](sheets/elevenlabs_p11_cinta-3d.jpg)
- **Composición:** la «O» sola, 36 an × 82 al; luego cinta de 62 an × 73 al.
- **Tipo y color:** blanco sobre negro; la cinta toma naranja y azul.
- **Material:** cinta retorcida de líneas finas, en 3D.
- **Movimiento:** el punto negro crece desde la «O» hasta ser el fondo (11,70–12,20) y «G» y «!» se apagan; la «O» se ablanda (12,30) y gira como cinta (12,40–13,10).
- **Salida:** se aplana en una onda.
- **Retiene porque:** la letra se deforma a la vista, sin cambiar de objeto.
- **En la suite:** no sale en HTML plano: WebGL/three o EffectCraft con capa 3D.
- **No copiar:** casi 2 s sin una palabra (11,70–13,65) y sin información nueva.

### P12 · 13,15 s · dura 1,68 s · «Type it.»
![P12](sheets/elevenlabs_p12_type-it.jpg)
- **Composición:** texto 39 an × 21 al y cursor de 0,7 an × 27 al a su derecha.
- **Tipo y color:** negro sobre blanco; cursor `#EC342D`.
- **Material:** cursor y onda de barras grises.
- **Movimiento:** la cinta se estira en horizontal y aparecen onda y cursor (13,15–13,45); apertura blanca desde el cursor (13,48–13,80); las letras entran separadas y se juntan; el cursor se va tragando la onda hasta dejarla en nada (13,80–14,65). Quieto 14,53–14,88.
- **Salida:** «Type» empieza a girar.
- **Retiene porque:** la voz se convierte en texto delante de uno.
- **En la suite:** `AM.typeCaret`; onda con `AM.waveform` y `scaleX` a 0 anclado en el cursor.
- **No copiar:** —

### P13 · 14,83 s · dura 1,77 s · «Hear it.»
![P13](sheets/elevenlabs_p13_hear-it.jpg)
- **Composición:** la misma línea; la onda sale a la derecha (13 an × 27 al).
- **Tipo y color:** «Hear» en serif itálica con degradado azul; «it.» negro.
- **Material:** texto, cursor y onda.
- **Movimiento:** «Type» se vuelca hacia arriba y «Hear» sube girando desde abajo (14,83–15,60); **«it.» no se mueve**; el cursor vuelve a soltar la onda (15,35–15,90) y late.
- **Salida:** el texto se apaga.
- **Retiene porque:** la frase es la de antes del revés: texto a sonido.
- **En la suite:** `rotationX` en las dos palabras con `transformOrigin` abajo; «it.» fuera de la animación.
- **No copiar:** el degradado en el texto (vetado por el piso Anti-Slop).

### P14 · 16,60 s · dura 0,90 s · la onda se vuelve pausa
![P14](sheets/elevenlabs_p14_pausa.jpg)
- **Composición:** onda y dos barras al centro; al final solo `II`, 4 an × 11 al.
- **Tipo y color:** gris y negro; el cursor pasa de rojo a negro.
- **Material:** barras.
- **Movimiento:** el texto se apaga (16,60–16,90); la onda se centra y crece; el cursor se parte en dos (16,75–17,00); la onda se recoge hacia las barras (17,00–17,45).
- **Salida:** `II` se corre a la izquierda.
- **Retiene porque:** el logo se construye con piezas que ya estaban.
- **En la suite:** dos `div` que se separan desde el cursor + barras con `scaleY` a 0.
- **No copiar:** la marca.

### P15 · 17,50 s · dura 2,51 s · «ElevenLabs × Bézier»
![P15](sheets/elevenlabs_p15_firma.jpg)
- **Composición:** una línea, 67 an × 9 al.
- **Tipo y color:** negro sobre blanco.
- **Material:** logo y firma del estudio.
- **Movimiento:** cada letra nace pequeña sobre la línea base y crece: «ElevenLabs» 17,50–18,10, «× Bézier» 18,10–18,80. Quieto desde 19,37; el audio se apaga entre 18,5 y 19,5.
- **Salida:** ninguna.
- **Retiene porque:** no retiene; firma.
- **En la suite:** `tl.from(letras, {scale: 0.4, autoAlpha: 0, stagger: 0.05, transformOrigin: "50% 100%"})`.
- **No copiar:** nombres ni logos.

## Diferencias con `STYLE.md`, `reels.csv` y `beats.csv`

- **No hay inversiones secas ni corte en «Closer.».** Todos los cambios de polaridad son aperturas circulares o desenfoques.
- **Los tiempos de `beats.csv` están comprimidos:** acaba en 13,5 s y el video dura 20,01. Reales: «Closer.» 2,90 (dice 1,5), selector 4,17 (2,8), `[whispers]` 8,02 (4,5), «GO!» 10,70 (6,5), cinta 11,70 (8,5), «Type it.» 13,15 (10,5), logo 17,50 (12,0).
- **Su patrón «loops de 12–14 s» no describe esta pieza**, que es la que más vistas tiene: 20 s y el último cuadro (logo en blanco) no enlaza con el primero (onda en negro).
- **No es «1 solo acento»:** azul, naranja, rojo y morado. El morado (9,10–10,70) no figura en `STYLE.md`.
- Los anillos de sonar son morados y pertenecen al paso «Go.» → «Go?», no a «GO!».
- El «toroide emblema» no es un plano aparte: es la «O» de «GO!» que se deforma, hecha de líneas finas.
- En «Type it.» el cursor primero **se traga** la onda; la suelta después, con «Hear».
- Faltan: la onda inicial, que hay **voz diciendo las palabras**, y el volteo «Type» → «Hear».

## Sin medir

Las curvas de cada movimiento salvo la primera apertura y el estirado de «Slower.», la fuente por superposición, los efectos separados de la música, el tempo (la medición no fue concluyente), y si alguna voz dice «もっと近く», «Type it» o «Hear it»: el transcriptor no oyó palabras entre 13,0 y 17,2 s y no está hecho para japonés.
