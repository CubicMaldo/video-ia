# Clyro (@eth.motion), plano por plano

- **Video:** `references/01_ui-motion-60fps/ethmotion/raw/01_clyro-apple-light-ui_60fps.mp4` · 1916×1078 · 60 fps · 17,37 s · 0 cortes. Recreación de un edit de `@creatoroly`.
- **Método (2026-12-31):** 1 041 cuadros extraídos con ffmpeg, revisados a la vista; posiciones y tamaños medidos sobre los píxeles; audio analizado, no escuchado.
- **Cómo leer:** `an` = % del ancho del cuadro, `al` = % del alto. Las curvas con cifras están medidas; donde dice «a ojo», no. «Retiene porque» es mi lectura, no un dato de audiencia.
- **Imágenes:** en `sheets/clyro_p*.jpg`, solo en este equipo (git las ignora). Son de terceros: referencia interna, nunca material de un video.

## Qué sostiene la pieza

| Regla | Medida |
| :--- | :--- |
| Una sola toma: cada plano nace del anterior | 0 cortes; la píldora se vuelve fondo, los verbos empujan al anterior, la mascota barre |
| Un solo objeto protagonista por momento | Nunca compiten dos cosas en movimiento, salvo cámara + un elemento |
| Mucho aire | El titular ocupa 27–41 an; solo «automates» llega a 73 an |
| La cámara nunca para del todo | En cada espera hay deriva o zoom lento |
| Tres colores de base | Crema `#FFFDF1`, azul `#309FF8`, tinta `#1E1C1A`–`#333233` |
| Un material físico entre tanto vector | La factura de papel arrugado, 6,45–7,15 s |
| Lo que se mueve rápido lleva desenfoque | Barrido, progreso, anillo de apps, entrada de texto |
| Pulso de la música | ~130 BPM (0,46 s); 5 de 16 cambios caen a ≤ 0,08 s de un ataque: no corta a golpe en todo |

**Tipografía:** es **Bricolage Grotesque**, la que ya trae la suite (`assets/fonts/`): coinciden las formas de g, y, a, t, r, p al superponerla. Ajuste usado: `opsz 36`, `wght 400`, tracking ≈ `-0.02em`. Los cuerpos de abajo son para un lienzo de 1920×1080.

## Planos

### P01 · 0,00 s · dura 0,85 s · «the store»
![P01](sheets/clyro_p01_the-store.jpg)
- **Composición:** una línea centrada en `y 50`; ancho 33,6 an → 30,5 an; altura de ascendente 10,9 al → 9,7 al. Todo lo demás, vacío.
- **Tipo y color:** Bricolage ≈ 162 px, `#333233` sobre `#FFFDF1`.
- **Material:** solo texto.
- **Movimiento:** cuadro 1 en blanco; «the» entra 0,05–0,15 s pasando de azul claro a tinta; «store» 0,15–0,30 s. Después, zoom hacia fuera y deriva a la izquierda (centro `x` 51,8 → 46,2).
- **Salida:** la línea se corre para hacer sitio a lo que sigue.
- **Retiene porque:** la frase queda incompleta y obliga a esperar el final.
- **En la suite:** `AM.blurWords(tl, ".w", 0.05, {y: 0, blur: 8, stagger: 0.1})` + color de `#9CCBFB` a tinta; deriva con `AM.cameraMove` en el contenedor, `ease: "none"`.
- **No copiar:** el primer cuadro totalmente vacío; en feed conviene que ya se lea algo.

### P02 · 0,85 s · dura 0,85 s · «that [builds]»
![P02](sheets/clyro_p02_that-builds.jpg)
- **Composición:** «the store that» + píldora de 19,9 an × 12,5 al, en la misma línea.
- **Tipo y color:** texto igual; píldora `#309FF8` con «builds» en blanco.
- **Material:** forma vectorial.
- **Movimiento:** la píldora entra por la derecha con desenfoque. Centro `x`: 79,0 (0,90) → 76,0 (0,95) → 74,3 (1,00) → 72,2 (1,10) → 66,6 (1,50): frenada fuerte y luego deriva lineal de cámara.
- **Salida:** la cámara sigue hasta dejar la píldora en el centro.
- **Retiene porque:** el único color del cuadro señala la palabra que importa.
- **En la suite:** `tl.from(pill, {x: 300, filter: "blur(10px)", duration: .25, ease: AM.ease.expo})` y el desplazamiento de la línea en paralelo.
- **No copiar:** nada propio de la marca; el azul se cambia por el acento del canal.

### P03 · 1,70 s · dura 0,55 s · mascota + «itself.»
![P03](sheets/clyro_p03_mascota-itself.jpg)
- **Composición:** la píldora pasa de `x 54,9` (1,70) a 50,4 (2,10) y empieza a crecer; «itself.» a su derecha.
- **Tipo y color:** «itself.» en gris claro.
- **Material:** mascota vectorial (cara de nube) dentro de la píldora.
- **Movimiento:** la mascota aparece en 1,70; «itself.» se desvanece hacia dentro 1,70–1,90; la cámara no para.
- **Salida:** la propia píldora es la transición.
- **Retiene porque:** un personaje con ojos atrae la mirada justo antes del cambio grande.
- **En la suite:** ícono propio como SVG; `AM.blurWords` para la palabra final.
- **No copiar:** la mascota y el nombre Clyro.

### P04 · 2,25 s · dura 0,40 s · la píldora llena la pantalla
![P04](sheets/clyro_p04_pildora-a-pantalla.jpg)
- **Composición:** de 26,5 an a 100 an; de un 3,3 % del área a pantalla completa en 0,40 s.
- **Tipo y color:** «builds» se apaga mientras crece; queda `#309FF8` con manchas suaves más claras (nubes desenfocadas, ~`#42A8F9`).
- **Material:** la misma forma; textura hecha con manchas difusas.
- **Movimiento (medido):** ancho 26,5 (2,20) · 30,8 (2,30) · 36,0 (2,37) · 46,0 (2,43) · 56,0 (2,47) · 71,2 (2,50) · 93,5 (2,53) · 100 (2,57). Es una entrada exponencial: casi nada y de golpe.
- **Salida:** el fondo azul queda como escenario de los verbos.
- **Retiene porque:** el botón que se miraba se traga el cuadro; no hay sitio por donde irse.
- **En la suite:** `AM.sharedMorph(tl, "#pill", "#pantalla", 2.2, {duration: .38, ease: "expo.in"})`, con 2–3 manchas `filter: blur(80px)` derivando dentro de `#pantalla`.
- **No copiar:** —

### P05 · 2,65 s · dura 0,80 s · «sells»
![P05](sheets/clyro_p05_sells.jpg)
- **Composición:** una palabra centrada, 27 an.
- **Tipo y color:** blanco, ≈ 263 px (mucho mayor que el titular).
- **Material:** texto sobre el azul.
- **Movimiento:** se escribe letra a letra con fundido y subida (s 2,57 · se 2,63 · sel 2,73 · sells 2,87). Luego sube: centro `y` 52 (2,90) → 48,8 (3,00) → 40,8 (3,30) → 34 (3,40) → 20 (3,50). Deriva lenta y salida acelerada.
- **Salida:** «automates» la empuja por arriba, desenfocada.
- **Retiene porque:** el salto de tamaño marca que empieza otra idea; cada verbo dura menos de 1 s.
- **En la suite:** `AM.blurWords` por letra (`stagger: .05`, `y: 30`); subida con `ease: "power2.in"` en el tramo final.
- **No copiar:** —

### P06 · 3,45 s · dura 1,00 s · «automates»
![P06](sheets/clyro_p06_automates.jpg)
- **Composición:** 73 an × 18 al, el texto más grande de la pieza.
- **Tipo y color:** blanco, ≈ 296 px.
- **Material:** texto.
- **Movimiento:** entra desde abajo con letras que se enderezan (3,50–3,80). Centro `y` 56,7 (3,70) · 49 (4,00) · 43,6 (4,20) · 38 (4,30) · 24 (4,40): rápido, lento, rápido.
- **Salida:** la empuja «grows».
- **Retiene porque:** el tramo lento da justo para leer; el rápido evita la espera.
- **En la suite:** una columna con los tres verbos y una sola curva por cambio, `AM.directionalBlur(..., {axis: "y"})` en la salida. `AM.pillSwap` sirve para el cambio de palabra, pero dentro de una píldora, no a este tamaño.
- **No copiar:** —

### P07 · 4,45 s · dura 0,52 s · «grows»
![P07](sheets/clyro_p07_grows.jpg)
- **Composición:** 41,5 an, centrado.
- **Tipo y color:** blanco, ≈ 287 px.
- **Material:** texto.
- **Movimiento:** misma subida que los anteriores; centro `y` 58 (4,70) → 53 (4,90).
- **Salida:** la mascota gigante sube desde abajo.
- **Retiene porque:** tercer verbo, cierra la enumeración de tres.
- **En la suite:** igual que P06.
- **No copiar:** —

### P08 · 4,97 s · dura 0,85 s · barrido con la mascota gigante
![P08](sheets/clyro_p08_barrido-mascota.jpg)
- **Composición:** la nube crece hasta tapar todo (5,30–5,37).
- **Tipo y color:** contorno negro grueso, relleno blanco.
- **Material:** la mascota extruida con volumen y mucho desenfoque de movimiento.
- **Movimiento (medido):** borde superior en `y` 98 (4,97) · 81,8 (5,07) · 54,3 (5,17) · 3,4 (5,27): acelera. Sale por arriba: borde inferior 84 (5,42) · 60 (5,52) · fuera en 5,82.
- **Salida:** detrás ya está el fondo en degradado azul → crema con «hire a».
- **Retiene porque:** es el único «golpe» grande y tapa el cambio de escena.
- **En la suite:** SVG propio a `scale` 3–4, `AM.directionalBlur(..., {axis: "y", from: 0, to: 40})`, cambiar el fondo cuando tapa. Para extrusión real, EffectCraft con capa 3D y motion blur.
- **No copiar:** usarlo más de una vez por pieza.

### P09 · 5,85 s · dura 0,60 s · «hire a developer»
![P09](sheets/clyro_p09_hire-a-developer.jpg)
- **Composición:** una línea de 36,4 an × 8 al en `y 52`.
- **Tipo y color:** ≈ 99 px; «dev» entra en azul y pasa a tinta antes de 6,30.
- **Material:** texto.
- **Movimiento:** «hire a» ya está al destaparse; «developer» se escribe.
- **Salida:** las palabras se separan para abrir hueco.
- **Retiene porque:** tras tres verbos enormes, el texto pequeño se siente como un giro.
- **En la suite:** `AM.typeCaret` sin cursor visible, o `AM.blurWords` por letra con color inicial de acento.
- **No copiar:** —

### P10 · 6,45 s · dura 0,70 s · factura en medio de la frase
![P10](sheets/clyro_p10_factura.jpg)
- **Composición:** el texto se abre de 36,4 an a 63–65 an; en el centro, papel de 19–21 an × 46 → 54 al.
- **Tipo y color:** serif en el papel; el resto igual.
- **Material:** factura arrugada con sombra. **Rotan tres**: «Motion design package» $2 750 (verde), «Website redesign» $6 400 (gris), «Video editing retainer» $1 950 (kraft). → Equivalente: textura de papel arrugado CC0 (Wikimedia Commons) + factura propia compuesta en FigCraft con precios reales y con fuente.
- **Movimiento:** el papel entra girando en 3D (6,47), cambia de factura hasta 6,70 y sigue creciendo (47,6 al → 54,4 al en 6,70–7,10). La apertura del texto frena (curva de salida).
- **Salida:** todo se lava a blanco 7,00–7,20.
- **Retiene porque:** textura y sombra reales tras 6 s de vector plano, y tres precios en 0,25 s que dan ganas de volver a mirar.
- **En la suite:** `tl.from(papel, {rotationY: -50, rotationZ: -8, z: -300, duration: .25})`, tres `<img>` alternadas con `tl.set`, y escala lenta.
- **No copiar:** las facturas ni las cifras; un precio inventado en un video de venta es una afirmación sin prueba.

### P11 · 7,15 s · dura 0,97 s · «seven apps every month.»
![P11](sheets/clyro_p11_seven-apps.jpg)
- **Composición:** dos líneas centradas y 7 íconos en anillo: ocupa `x` 26–73 y `y` 5–92; cada ícono ~7 an × 13,6 al.
- **Tipo y color:** «seven apps» en tinta, «every month.» en `#3688BA`. Íconos `#F04E6F`, `#8D51F7`, `#A8A4EF`, `#F694EE`, `#FAF16D`, `#F7BC70`, `#D970F8`, cada uno con una letra.
- **Material:** cuadrados redondeados genéricos.
- **Movimiento:** aparecen escalonados en el sentido del reloj (7,20–7,50); el anillo gira despacio y en 8,00–8,15 se cierra (46,6 → 37 an) y se apaga.
- **Salida:** fundido con escala hacia la rejilla (8,12–8,27).
- **Retiene porque:** el número se ve, no solo se lee.
- **En la suite:** 7 `div` en círculo, `AM.blurWords` con `stagger: .045`, `tl.to(anillo, {rotation: 25, ease: "none"})`, cierre con `scale: .8`.
- **No copiar:** las paletas moradas y rosas (7 colores rompen el límite de 3 del piso Anti-Slop).

### P12 · 8,12 s · dura 1,13 s · rejilla de marketplaces
![P12](sheets/clyro_p12_rejilla-marketplaces.jpg)
- **Composición:** bento de 60 an × 85 al (`x` 22,7–83,1); píldora blanca de prompt al centro, ~28 an × 16 al.
- **Tipo y color:** logos en gris (`#BBBFC2`, `#979B9E`) sobre `#F1FAF9`.
- **Material:** logos de terceros desaturados.
- **Movimiento:** respiración lenta.
- **Salida:** zoom a una celda.
- **Retiene porque:** todo en gris deja la píldora como único punto activo y anuncia que una celda se va a encender.
- **En la suite:** rejilla CSS con celdas de tamaño desigual; `AM.breathe(tl, ".rejilla", 8.2, 1, {amp: .02})`.
- **No copiar:** Shopify, Woo, eBay, Amazon, Wix. Usar solo logos de integraciones que el cliente tenga de verdad.

### P13 · 9,25 s · dura 1,10 s · la mano arrastra la integración
![P13](sheets/clyro_p13_arrastre-shopify.jpg)
- **Composición:** la celda elegida queda junto a la píldora; rejilla a 92,6 an.
- **Tipo y color:** celda verde `#66A964` al activarse; en la píldora queda una etiqueta verde pálido.
- **Material:** guante blanco de dibujo animado con contorno.
- **Movimiento:** zoom ×1,43 en 0,25 s (9,20–9,50); la mano entra por la derecha (9,30), agarra (9,6–10,0), arrastra (10,0–10,25), la etiqueta aparece (10,27–10,40) y la mano se va arriba a la izquierda (10,30–10,65). La cámara vuelve a centrar.
- **Salida:** misma escena; empieza el tecleo.
- **Retiene porque:** hay una causa visible: alguien hace algo y la pantalla responde.
- **En la suite:** bloque `cursor-drag-drop` del catálogo (cambiando la flecha por un puntero propio) o `AM.cursorArc` + `tl.to` del logo siguiendo la misma curva.
- **No copiar:** el guante de dibujos animados si el tono de la pieza es sobrio.

### P14 · 10,35 s · dura 2,35 s · tecleo del prompt
![P14](sheets/clyro_p14_tecleo-prompt.jpg)
- **Composición:** píldora ~64 an × 18 al; la cámara se aleja (rejilla 82 → 70,7 an, 11,0–12,0).
- **Tipo y color:** etiqueta + «bring my stuff from shopify» en tinta sobre blanco.
- **Material:** UI.
- **Movimiento:** 27 caracteres en 0,70 s (11,25–11,95), ≈ 38 por segundo; espera 11,95–12,65.
- **Salida:** fundido corto (12,70–12,77).
- **Retiene porque:** el pedido del usuario en sus palabras es el resumen del producto.
- **En la suite:** `AM.typeCaret(tl, "#prompt", "…", 11.25, {cps: 38, hold: 0.7})` + `AM.cameraMove` hacia `scale: .86`.
- **No copiar:** —

### P15 · 12,70 s · dura 2,03 s · barra de progreso
![P15](sheets/clyro_p15_progreso.jpg)
- **Composición:** mascota + «Transfering...» y barra de ~4 al de grosor; porcentaje debajo. La cámara sigue la punta: el borde del relleno se queda en `x` ~52 y el texto sale por la izquierda.
- **Tipo y color:** texto gris azulado `#A0B0BF`; barra `#14BEFB`; fondo `#F1F9FB`.
- **Material:** UI.
- **Movimiento (medido):** 0 % (12,9) · 9 % (13,3) · 15 % (13,4) · 31 % (13,5) · 69 % (13,6) · 85 % (13,7) · 95 % (13,9) · 100 % (14,2). Curva en S muy marcada, desenfocada en el pico. 100 % se sostiene 0,5 s.
- **Salida:** fundido rápido (14,73–14,77).
- **Retiene porque:** arranca lenta y de pronto vuela; la cámara convierte una barra en un viaje.
- **En la suite:** `AM.odometer` o un contador con `ease: "expo.inOut"` en `1.3 s`, `scaleX` de la barra con la misma curva y `AM.cameraMove` compensando el avance.
- **No copiar:** la errata «Transfering» (es «Transferring»).

### P16 · 14,75 s · dura 0,92 s · logo
![P16](sheets/clyro_p16_logo.jpg)
- **Composición:** mascota + «Clyro» centrados en 50/50; de 12,8 an a 9,8 an.
- **Tipo y color:** tinta sobre crema.
- **Material:** logo.
- **Movimiento:** llega grande y desenfocado, se enfoca y se encoge frenando: 12,8 (14,80) · 11,5 (15,00) · 10,4 (15,30) · 9,8 (15,60).
- **Salida:** glitch digital (15,67–15,77).
- **Retiene porque:** el logo pequeño y quieto contrasta con todo lo anterior.
- **En la suite:** `tl.from(logo, {scale: 1.3, filter: "blur(12px)", duration: .8, ease: AM.ease.settle})`.
- **No copiar:** —

### P17 · 15,67 s · dura 1,70 s · firma del autor
![P17](sheets/clyro_p17_cierre.jpg)
- **Composición:** marca pequeña + píldora azul «@eth.motion» ~19,5 an × 23 al, centro `y` 53,7.
- **Tipo y color:** blanco sobre azul.
- **Material:** vector.
- **Movimiento:** entra con bloques de glitch y queda inmóvil.
- **Salida:** fin; el bucle vuelve al blanco de P01.
- **Retiene porque:** no retiene; es la firma.
- **En la suite:** bloque `glitch` o `rgb-glitch-text` si hiciera falta.
- **No copiar:** la firma, y los 1,6 s quietos.

## Diferencias con `STYLE.md` y `beats.csv`

- No es un cambio de palabra en la píldora: la píldora **se vuelve el fondo** y los verbos suben a pantalla completa. Falta «grows».
- Falta el anillo «seven apps every month.» (P11) y el arrastre con la mano (P13).
- La «nube 3D» es la mascota usada como barrido.
- La píldora no tiene un halo apreciable.
- El cierre son dos planos: logo Clyro y luego la firma.
- La fuente no es SF Pro ni Inter: es Bricolage Grotesque.

## Sin medir

Los sonidos uno por uno (el audio es instrumental, sin voz), el tono exacto del degradado de P08 y la curva de giro del papel.
