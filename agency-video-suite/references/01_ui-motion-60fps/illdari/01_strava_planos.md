# Concepto Strava (@Illdari_M), plano por plano

- **Video:** `references/01_ui-motion-60fps/illdari/raw/01_strava-map-3d-phone-ai_60fps.mp4` · **1080×1080** · 60 fps · 20,21 s · 2 saltos duros (ambos fundidos a blanco). Concepto no oficial, lo dice su último cuadro.
- **Método (2026-12-31):** 1 210 cuadros extraídos con ffmpeg y revisados en tiras (cada 0,1 s); tamaños, colores y posiciones medidos sobre los píxeles; audio analizado, no escuchado.
- **Cómo leer:** `an` = % del ancho, `al` = % del alto. «A ojo» = sin medir. «Retiene porque» es mi lectura, no un dato de audiencia.
- **Imágenes:** en `sheets/strava_p*.jpg`, solo en este equipo (git las ignora). Son de terceros: referencia interna, nunca material de un video.

## Qué sostiene la pieza

| Regla | Medida |
| :--- | :--- |
| **El mapa es plano, visto desde arriba** | Sin inclinación ni edificios extruidos; el único 3D es el teléfono (12,0–15,9 s) |
| La vida del mapa viene de lo que le pasa | Ruta que crece, contadores, cámara que se acerca, medallas que aparecen, color que cambia en la ruta |
| Cada cambio de escena tiene su efecto, teñido de naranja | Niebla (1,0), onda (4,0), niebla y gota (9,7), barrido (15,8) |
| Un elemento pasa de una escena a la siguiente | El botón Run baja y se queda como botón del panel; la ruta del mapa aparece dentro del teléfono |
| Texto muy corto, siempre solo | 7 frases de 1 a 5 palabras; nunca dos a la vez |
| Abre y cierra con el mismo color | Melocotón claro en el primer y el último cuadro: enlaza en bucle |
| Quieto casi nunca | Solo 7,07 (0,13 s), 18,3–19,2 y el último cuadro |
| Pulso | ~128 BPM (0,47 s); 8 de 12 cambios a ≤ 0,08 s de un ataque, al azar saldría 61 %: sin indicio claro |

**Tipografía:** sans neutra (a ojo, SF Pro o Inter; sin superponer), con mucho espaciado en «Going for a», «Make it count!» y «Captures it». En la suite: Bricolage Grotesque.
**Color:** naranja rojizo `#B52605` (botón, logo), oscuro `#252525`, mapa `#293C4F`; ruta azul, salida verde y medalla dorada (a ojo).

## Planos

### P01 · 0,00 s · dura 1,30 s · «Going for a»
![P01](sheets/strava_p01_going-for-a.jpg)
- **Composición:** una línea centrada, 62 an × 10 al.
- **Tipo y color:** negro sobre blanco; el cuadro 1 es melocotón liso y aclara en 0,3 s.
- **Material:** texto, líneas de velocidad finas y rectángulos naranjas sueltos.
- **Movimiento:** las letras entran desde la derecha, muy separadas y desenfocadas (0,20), y se juntan frenando (0,30–0,80).
- **Salida:** 1,00–1,30, una niebla naranja sube y deja el fondo oscuro.
- **Retiene porque:** la frase queda abierta: ¿para qué?
- **En la suite:** `AM.blurWords` por letra con `x` grande + `letterSpacing` de 0,3em a 0,05em.
- **No copiar:** 0,2 s sin nada legible al abrir.

### P02 · 1,30 s · dura 1,40 s · elegir «Walk»
![P02](sheets/strava_p02_selector-walk.jpg)
- **Composición:** fila de botones redondos (~21 an cada uno) a media altura, 93 an × 28 al.
- **Tipo y color:** blanco sobre `#252525`; el elegido gana un aro naranja.
- **Material:** UI reconstruida y puntero.
- **Movimiento:** la fila llega corriendo de lado (1,30–1,80); el puntero entra con desenfoque y el aro se enciende 2,05–2,30.
- **Salida:** la fila se corre.
- **Retiene porque:** las palabras «Walk, Run, Ride» contestan la frase anterior sin escribirlo.
- **En la suite:** `AM.cursorArc` + `tl.to(aro, {borderColor})`; fila con `x` y `ease: AM.ease.expo`.
- **No copiar:** el halo naranja alrededor del botón (vetado por el piso Anti-Slop).

### P03 · 2,70 s · dura 1,30 s · cambia a «Run»
![P03](sheets/strava_p03_carrusel-run.jpg)
- **Composición:** igual, con «Run» al centro.
- **Tipo y color:** igual.
- **Material:** UI.
- **Movimiento:** el carrusel avanza un puesto (2,70–3,30) mientras el puntero gira y se deforma; aro encendido 3,30; quieto el resto.
- **Salida:** clic.
- **Retiene porque:** la primera elección no era; hay una segunda.
- **En la suite:** `tl.to(fila, {x})` + `AM.directionalBlur` en el puntero.
- **No copiar:** la deformación del puntero a media vuelta, que se lee como error.

### P04 · 4,00 s · dura 0,95 s · clic: onda y mapa
![P04](sheets/strava_p04_clic-y-mapa.jpg)
- **Composición:** botón rojo 18 an al centro; «Make it count!» arriba, 82 an × 4,3 al.
- **Tipo y color:** botón `#B52605`; texto blanco muy espaciado.
- **Material:** onda dibujada alrededor del botón; mapa vectorial.
- **Movimiento:** el botón se llena de rojo (4,05), dos aros irregulares se abren (4,10–4,40) y detrás aparece el mapa; aparece el punto azul (4,40).
- **Salida:** el botón cae (4,95–5,10).
- **Retiene porque:** un solo clic cambia todo el cuadro.
- **En la suite:** 2 `circle` SVG con `feTurbulence` que escalan; mapa con `opacity` debajo.
- **No copiar:** —

### P05 · 4,95 s · dura 1,05 s · el botón se vuelve panel
![P05](sheets/strava_p05_boton-a-panel.jpg)
- **Composición:** mapa arriba (~2/3) y panel oscuro abajo (~1/3): botón al centro, tiempo y distancia a los lados.
- **Tipo y color:** blanco; ritmo «05:30» grande, ~20 an.
- **Material:** UI.
- **Movimiento:** el botón cae desenfocado y sube ya dentro del panel (5,10–5,40); «00:00» nace sobre el mapa y rueda hasta «05:30» (5,60–5,90).
- **Salida:** ninguna; sigue la misma escena.
- **Retiene porque:** se ve de dónde sale cada cosa: no hay corte que perderse.
- **En la suite:** `AM.sharedMorph(tl, "#run", "#run-panel", 4.95)`; `AM.odometer` para el ritmo.
- **No copiar:** —

### P06 · 6,00 s · dura 2,05 s · la carrera en vivo
![P06](sheets/strava_p06_ruta-en-vivo.jpg)
- **Composición:** la misma; lema dentro del panel.
- **Tipo y color:** «Every **Run** has a story»; mapa oscurecido para que manden ruta y ritmo.
- **Material:** ruta vectorial, punto de salida, racha «3 week streak».
- **Movimiento (medido):** la ruta crece: punta a 3,5 % del punto de salida (6,2) → 12,9 % (7,8). Tiempo 02:24 → 25:35 y distancia 0,46 → 4,86 km corriendo; la cámara sigue la punta.
- **Salida:** el panel baja y se va (7,90–8,20).
- **Retiene porque:** hay tres cosas avanzando hacia una meta (5 km).
- **En la suite:** `stroke-dashoffset` de la ruta con el mismo progreso que los contadores; `AM.cameraMove` siguiendo la punta.
- **No copiar:** el panel queda al 30–50 % de brillo: en teléfono no se lee.

### P07 · 8,05 s · dura 1,60 s · mapa a pantalla completa y medallas
![P07](sheets/strava_p07_medallas.jpg)
- **Composición:** ruta en diagonal; medalla «PR» a media ruta con «Your fastest 5k» (rótulos de ~2 al).
- **Tipo y color:** mapa azul `#293C4F`, ahora claro; medalla dorada.
- **Material:** mapa e íconos.
- **Movimiento:** acercamiento (8,05–8,30); tres medallas orbitan y se juntan en una (8,40–8,90); el rótulo se ilumina letra a letra; 9,20–9,70 la ruta recorrida se tiñe de rojo desde el inicio.
- **Salida:** niebla clara desde arriba (9,60–9,90).
- **Retiene porque:** premio visible justo después del esfuerzo.
- **En la suite:** `AM.cameraMove` de escala; segundo `path` rojo con `dashoffset` encima del azul.
- **No copiar:** rótulos de 2 al: ilegibles.

### P08 · 9,70 s · dura 0,85 s · la gota naranja
![P08](sheets/strava_p08_gota.jpg)
- **Composición:** un punto (~10 an) subiendo por el centro, con estela.
- **Tipo y color:** naranja sobre melocotón.
- **Material:** vector y rayas blancas verticales.
- **Movimiento:** sube y frena (9,90–10,40); en 10,50 se cuadra y se vuelve el ícono.
- **Salida:** es el logo.
- **Retiene porque:** un objeto solo en un cuadro limpio tras 8 s densos.
- **En la suite:** `div` redondo + `borderRadius` 50 % → 12 % y estela con `linear-gradient`.
- **No copiar:** —

### P09 · 10,55 s · dura 1,45 s · el logo «Captures it»
![P09](sheets/strava_p09_logo.jpg)
- **Composición:** ícono + nombre, 69 an × 19 al, centrado.
- **Tipo y color:** `#AD2503` sobre crema con viñeta suave.
- **Material:** logo.
- **Movimiento:** el nombre sale de detrás del ícono (11,00–11,40); el lema se escribe letra a letra (11,30–11,90); dos líneas finas cruzan arriba y abajo.
- **Salida:** entran fotos detrás (11,90).
- **Retiene porque:** el lema se completa despacio.
- **En la suite:** máscara `overflow: hidden` + `tl.from(nombre, {x: "-100%"})`.
- **No copiar:** marca y logo ajenos.

### P10 · 12,00 s · dura 1,20 s · fotos y el teléfono que asoma
![P10](sheets/strava_p10_fotos-y-telefono.jpg)
- **Composición:** 5 fotos de corredores en rejilla desigual tras el logo; el teléfono entra desde abajo y ocupa la mitad.
- **Tipo y color:** todo lavado hacia naranja.
- **Material:** fotos con datos encima; teléfono 3D rojo, visto por detrás. → Equivalente: fotos propias o CC0; teléfono GLTF propio sin marca.
- **Movimiento:** las fotos aparecen (12,00–12,30); el teléfono sube (12,10–13,00) y el fondo se desenfoca.
- **Salida:** el teléfono empieza a girar.
- **Retiene porque:** primer material «real» de la pieza, y un objeto que se acerca.
- **En la suite:** bloque `vfx-iphone-device` del catálogo o EffectCraft con capa 3D; fondo con `AM.rackFocus`.
- **No copiar:** el logo de la manzana ni las fotos.

### P11 · 13,20 s · dura 1,85 s · media vuelta: «you can share it»
![P11](sheets/strava_p11_telefono-gira.jpg)
- **Composición:** teléfono 52 an, cortado por abajo; frase arriba, ~66 an.
- **Tipo y color:** blanco; el fondo pasa de naranja al mismo mapa, desenfocado.
- **Material:** teléfono 3D con la ruta de P07 en la pantalla.
- **Movimiento:** gira de espaldas a de frente (13,00–13,70), de canto en 13,20; las palabras entran en 13,30 · 13,50 · 13,70 · 13,80; quieto y leyendo hasta 14,7.
- **Salida:** la frase sube y se va (14,70–15,00); el teléfono se centra.
- **Retiene porque:** la pantalla enseña lo que acaba de pasar: cierra el círculo.
- **En la suite:** `rotationY: 180` en `vfx-iphone-device`, `ease: "power3.inOut"`, 0,7 s.
- **No copiar:** —

### P12 · 15,05 s · dura 0,80 s · el aro que orbita
![P12](sheets/strava_p12_aro.jpg)
- **Composición:** teléfono entero centrado; un aro naranja inclinado lo rodea.
- **Tipo y color:** naranja más claro que el botón.
- **Material:** trazo con brillo.
- **Movimiento:** el aro se dibuja (15,10–15,50) pasando por delante y por detrás.
- **Salida:** barrido horizontal con desenfoque a blanco (15,75–15,90).
- **Retiene porque:** movimiento nuevo cuando el teléfono ya se había leído.
- **En la suite:** elipse SVG en dos mitades (una con `z-index` detrás) + `AM.trimConnect`; salida con `AM.directionalBlur` en `x`.
- **No copiar:** el brillo del trazo; es adorno sin información.

### P13 · 15,85 s · dura 1,70 s · «Start your story»
![P13](sheets/strava_p13_start-your-story.jpg)
- **Composición:** una línea centrada, 64 an × 10 al.
- **Tipo y color:** negro sobre blanco puro.
- **Material:** texto y un bloque naranja que hace de cursor.
- **Movimiento:** el bloque descubre «Start» (15,90–16,20); «your» (16,35) y «story» (16,50); luego se apagan en el mismo orden y queda «story» (17,05).
- **Salida:** desenfoque (17,55).
- **Retiene porque:** la frase se reduce a la palabra de la marca.
- **En la suite:** máscara que barre + `AM.sayWords`; salida con `opacity` escalonada.
- **No copiar:** —

### P14 · 17,60 s · dura 2,61 s · marca y aviso
![P14](sheets/strava_p14_aviso.jpg)
- **Composición:** isotipo 18 an × 25 al al centro; dos líneas pequeñas abajo (46 an × 6,5 al).
- **Tipo y color:** isotipo `#DB3119`; «Independent project by Illdari. Not an official release.» en gris.
- **Material:** logo.
- **Movimiento:** quieto 0,9 s y fundido al melocotón del inicio (19,20–19,85).
- **Salida:** bucle.
- **Retiene porque:** no retiene; firma.
- **En la suite:** `tl.to` de `opacity` y color de fondo igual al del cuadro 1.
- **No copiar:** el isotipo. **Sí copiar** la idea de avisar que es un concepto.

## Diferencias con `STYLE.md`, `reels.csv` y `beats.csv`

- **El mapa no está en perspectiva 3D.** Es cenital y plano; `STYLE.md` lo da como la gran diferencia con Candela y los cuadros no lo muestran.
- El video mide 1080×1080, no 1280×720.
- El botón Run **no** se convierte en el pin: baja y queda como botón del panel. El pin es un punto azul aparte.
- El aro naranja no cierra hacia el texto: sale todo con un barrido lateral.
- Falta en la tabla la escena de las 5 fotos y el aviso de «proyecto independiente».

## Sin medir

El acercamiento exacto del mapa, la curva del giro del teléfono, los efectos de sonido separados de la música y la fuente por superposición.
