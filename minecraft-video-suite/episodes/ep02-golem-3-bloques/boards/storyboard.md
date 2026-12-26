# Storyboard: "La regla de los 3 bloques" (9:16, 32,5 s, 24 fps, 779 cuadros)

**Idea:** un jugador se salva de un Iron Golem con el truco de siempre, tres bloques de tierra, y lo disfruta demasiado. El Golem no discute la regla: pone un bloque bajo sus pies y la cuenta deja de dar.
El video abre con un puño que llega y cierra con otro que también llega.

Estado: **historia, lámina y borrador de animación (v5) aprobados el 2026-12-22**. Narración reescrita y aprobada el mismo día; tiempos según la toma `h`, tras la revisión del borrador v2. Textos de la lámina en `boards/lamina.json`.

## Dirección y de dónde sale

| Decisión | Referencia o regla en que se apoya |
| :-- | :-- |
| Bare Bones con `Closest`, cielo azul saturado con horizonte claro, sol suave y `Bloom` contenido | `mc-blender-cinematic`, pasos 2, 3, 4, 7 y 8; `speedsilver-sword4000-style.md` §2.2 |
| Cada plano: una acción y una pose final sostenida; cámara casi fija con deriva | ídem §2.3 y §2.4 |
| Abrir con el golpe ya dado y contarlo después | `storyboard`, test del cuadro 1; `dimaxxing-style.md` §3.1 (el mejor plano primero) |
| La voz llama "tocar la puerta" a un puñetazo y responde al esfuerzo del Golem con una flor | `speedsilver-sword4000-style.md` §8.1, punto 1 (subestimar) |
| El corte va a lo que la voz anuncia: "El único testigo fue un Golem", "pegó donde pudo" | ídem §7.3 |
| Corte seco a la cabeza del Golem | `dimaxxing-style.md` §4.1, V3 (corte a la revelación) |
| Se ve que la regla funciona antes de romperla | ídem §4.1, V2 (mostrar la prueba) |
| Jugador pequeño junto a algo enorme, los dos en cuadro | ídem §4.1, V6 y §2.2, regla 2 (contraste de escala) |
| Solo dos momentos con tratamiento: silencio de la flor y bloque del Golem | ídem §4.1, regla 1 (1 de cada 3 o 4 chistes) |
| Música que se corta en seco antes del remate | ídem §7.1, regla 1; `mc-style-speedsilver`, punto 6 |
| Sin memes ni zoom de impacto. Temblor suave de cámara en las pisadas del Golem, pedido por el usuario | `speedsilver-sword4000-style.md` §8.2 y `dimaxxing-style.md` §4.1 (lo que no usan) |
| Mediana de 2,0 s por plano. Son 12 tomas para 18 cuadros: los cuadros que salen «Sin corte» siguen en la misma toma | `dimaxxing-style.md` §5 (medianas de 2,0 a 3,9 s). Dentro del rango de SpeedSilver §9.1 (1,7–2,4 s) |
| Emoción por pose, cuerpo rígido y cadencia | `cadencia-variable.md` §4, §5 y §7 |
| Un solo verbo y un solo momento firma | `IMPECCABLE-VIDEO-FLOOR.md` §7 y §9 |
| Composición pensada en vertical: la torre con el jugador encima llena el 9:16 | ídem §9 (diseño vertical nativo) |
| Sin gráficos en pantalla | `docs/WORKFLOW.md`, subtítulos: sin datos ni precisiones |

**Verbo de movimiento:** subir un bloque. La cámara sube un bloque con cada uno que pone el jugador (cuadros 6 a 8). Solo vuelve a hacerlo cuando lo pone el Golem (cuadro 16). Ese es el momento firma.

**Composición que vuelve:** quien pega a la izquierda, quien recibe a la derecha, vistos de lado. Cuadro 1: el jugador y el aldeano. Cuadro 9: el Golem falla. Cuadro 18: el Golem y el jugador.

**Cadencia a 24 fps:** `C1` = hold 1, `C2` = 2, `C3` = 3, `C4` = 4, `C6` = 6. Cámara, flor, bloque en el aire y partículas van en todos los cuadros. Sin *motion blur*.

## Personajes

- **Jugador:** `Simple Rig`, skin Steve de Bare Bones, extremidades de un bloque. Caras planas de `mc_faces.py`: `neutral`, `mirar_izq`, `parpadeo`, `aburrido`, `triste`, `asombro` y `golpe`.
- **Golem:** rig de Trainguy con textura de Bare Bones. No cambia de cara nunca. Actúa con la cabeza, un brazo entero y el tiempo que tarda.
- **Aldeano:** rig de Boxscape con los brazos cruzados de Java. No los descruza ni al caer.
- **Amapola:** la misma desde el cuadro 11 hasta el corte. El Golem no la suelta.

**Manos del Golem:** con la derecha, la que da a cámara, falla los golpes, atrapa la flor y da el golpe final. La izquierda queda tapada por el cuerpo en los planos de lado. De ahí sale el bloque.

## Cuadros

La columna "Frase" es el ancla para retemporizar. Los tiempos salen de `edit/voice.words.json` y de `frases` en `edit/montaje.json`.

### Acto 1. El malentendido

| # | Tiempo (cuadros) | Frase | Pose y composición (foco) | Cámara | Acción y pose final | Cadencia | SFX | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | 0,0–1,7 (1–40) | Voz desde 0,3: "Solo iba a tocar la puerta." | De lado: jugador a la izquierda, brazo recto. El puño ya toca la nariz del aldeano, que sale por una puerta abierta a la derecha. Entre los dos, al fondo, un Golem enorme de espaldas (foco: puño y nariz) | Lateral, 35 mm, deriva lenta hacia la puerta | Empieza en el contacto. El aldeano se tiñe de rojo, como al recibir daño, y cae de espaldas, tieso como una tabla, con los brazos cruzados. Final: jugador con el puño todavía en el aire | Jugador `C6` en el contacto (shock, 2 poses); aldeano `C2`, caída `C1` | Golpe en 0,0; cuerpo contra madera | Sin corte |
| 2 | 1,7–3,7 (41–88) | "El aldeano abrió antes." | Misma toma. Queda la hoja de la puerta abierta junto al puño (foco: puño) | La misma deriva | Mira el puño. Mira la puerta. Sin bajar el brazo, lo corre un poco y toca dos veces, muy educado. Al fondo, la cabeza del Golem empieza a girar. Final: puño contra la puerta | `C2` (normal); Golem `C4` | Dos toques de madera | Corte |
| 3 | 3,7–5,9 (89–141) | "El único testigo fue un Golem." | El Golem en tres cuartos, a la altura de los ojos: empieza de espaldas y termina con la cara y los ojos rojos a la vista (foco: ojos) | A la altura de la cabeza, 46 mm, avance lento. Temblor en las dos pisadas | Clava la mirada en el jugador, gira el cuerpo en tres poses con los brazos bajos y pisa fuerte. Levanta los brazos, los baja y pisa otra vez. Final: inclinado hacia delante, brazos abiertos | `C4` (peso, amenaza) | Dos pisadas de hierro. Entra la música | Corte |

### Acto 2. La regla

| # | Tiempo (cuadros) | Frase | Pose y composición (foco) | Cámara | Acción y pose final | Cadencia | SFX | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 4 | 5,9–8,0 (142–192) | "Cualquiera habría seguido corriendo." | De frente por la calle. Jugador delante y Golem detrás, a unos 17 bloques, los dos completos. El Golem ya dejó atrás la puerta abierta y camina por el centro de la calle, sin rozarla (foco: jugador) | Frontal, 70 mm, retrocede con él y lo deja llegar. Temblor suave en cada pisada | Corre en serio, inclinado y braceando. Mira atrás. En "corriendo" se endereza y camina hasta el cruce mientras lleva la mano derecha a la espalda. Final: se detiene con la mano atrás | Jugador `C1` mientras corre, para que no vibre con la cámara, y `C2` al caminar (se le pasa el susto); Golem `C4` | Grava rápida contra pasos de hierro | Sin corte |
| 5 | 8,0–11,1 (193–267) | "Pero a tres bloques del suelo, un Golem ya no llega." | Misma toma, ya en el cruce de caminos. El Golem sigue viniendo por la calle, sobre su hombro (foco: bloque de tierra) | La misma, a la altura del pecho, casi fija. El temblor crece con cada paso | Saca de detrás de la espalda un bloque de tierra, lo lanza al aire como una moneda y lo recibe sin mirar, dos veces. Con cada caída, el Golem está más cerca. Final: el bloque en la palma | `C2` (confiado); bloque `C1`; Golem `C4` | Roce de tierra al sacarlo; tierra en la palma, pasos de hierro a lo lejos | Corte |
| 6 | 11,1–12,8 (268–308) | "Puso el primero sin apurarse." | De cuerpo entero, en tres cuartos, a la derecha. El Golem viene por la calle, a la izquierda, a unos 12 bloques (foco: pies) | Tres cuartos, 30 mm. **Sube un bloque** con él, en curva suave | Salto corto, bloque debajo, cae de pie. Se acomoda. Final: brazos sueltos, uno arriba | `C2` | Bloque de tierra | Sin corte |
| 7 | 12,8–14,5 (309–349) | "El segundo, mirando al Golem." | Misma toma. El Golem a unos 6 bloques, entre las casas (foco: nuca del jugador) | **Sube otro bloque** | Gira la cabeza hacia el Golem y salta así, sin mirar lo que pone. Final: dos arriba, todavía de espaldas a cámara la cabeza | `C2` | Bloque, pasos fuertes | Sin corte |
| 8 | 14,5–16,8 (350–404) | "En el tercero ya estaba aburrido." | Misma toma. El Golem llega junto a la torre; su cabeza queda por debajo de las botas (foco: jugador) | **Sube el tercero** y se detiene en la deriva | Tercer bloque. Vuelve la cara al frente, se lleva las manos a la espalda y golpea el piso con el pie, con los párpados caídos. Abajo, el Golem agita los brazos. Final: aburrido | `C2`; Golem `C4` | Tercer bloque, último paso, silencio de pasos | Corte |

### Acto 3. La burla

| # | Tiempo (cuadros) | Frase | Pose y composición (foco) | Cámara | Acción y pose final | Cadencia | SFX | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 9 | 16,8–19,5 (405–467) | "El Golem pegó donde pudo: en la tierra." | De lado, completo: Golem a la izquierda, torre a la derecha, jugador arriba. Llena el alto del cuadro (foco: tercer bloque) | Lateral, 35 mm, fija con deriva mínima | Brazo atrás en "pegó". Antes de "en la tierra" sube recto y se estrella en la mitad alta del tercer bloque. La torre no se mueve; saltan esquirlas planas. Final: puño clavado, el jugador se inclina para mirarlo | Golem `C4`, golpe `C1`, contacto `C6`; jugador `C2` | Hierro contra tierra | Corte |
| 10 | 19,5–21,3 (468–512) | "Probó de nuevo, por compromiso." | Detalle: botas sobre el borde y, debajo, el lugar del golpe (foco: bota) | Lateral, 70 mm, fija | El puño vuelve al mismo punto, con menos fe. El jugador levanta una pierna entera, como quien deja pasar una escoba. En "compromiso", el puño da un toquecito más. Final: la pierna sigue arriba | `C2` ambos | Golpe flojo; toque | Corte |
| 11 | 21,3–23,1 (513–555) | "Conmovido por el esfuerzo, el jugador…" | Contrapicado desde la altura de la cabeza del Golem: el jugador contra el cielo, con cara de pena (foco: amapola) | 28 mm, avance mínimo | Saca la mano de detrás de la espalda con una amapola. La sostiene al borde, muy formal. Final: brazo extendido sobre el vacío | `C2` | Tela, viento leve | Corte |
| 12 | 23,1–24,7 (556–593) | "…le tiró una flor." + silencio de 0,5 s | Desde encima del hombro del jugador, hacia abajo, del mismo lado que los planos laterales: la cara del Golem levantada (foco: flor que cae) | Picado, 46 mm, fija | La flor cae girando. El Golem adelanta la mano derecha y la flor aterriza en la palma en 24,4. Final: flor diminuta en una mano enorme | Flor `C1`; Golem `C4` | La flor casi no suena. **La música se corta ahí** | Corte |

### Acto 4. La resta

| # | Tiempo (cuadros) | Frase | Pose y composición (foco) | Cámara | Acción y pose final | Cadencia | SFX | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 13 | 24,7–25,6 (594–614) | "El Golem la aceptó." | En tres cuartos: el Golem a la izquierda con la amapola; la torre completa a la derecha, con el jugador arriba (foco: flor) | Tres cuartos, 42 mm, avance muy lento | Baja la cabeza hacia la flor y después baja el brazo. Final: el brazo al costado | `C4` (peso) | Hierro que cruje, nada más | Sin corte |
| 14 | 25,6–27,6 (615–662) | "Después contó los bloques." | Misma toma. Los tres bloques se ven enteros y separados, a la derecha (foco: torre) | El mismo avance | La cabeza baja bloque por bloque: tres paradas, de arriba abajo. Final: mirando el de abajo | `C4` | Tres crujidos cortos | Corte |
| 15 | 27,6–28,5 (663–684) | Silencio | La composición del 9, exacta: Golem a la izquierda, torre a la derecha (foco: mano izquierda) | Lateral, 35 mm, fija | De detrás del cuerpo sale la mano izquierda con un bloque de tierra de tamaño real (27,8) y lo sostiene delante. El jugador suelta los brazos, primero uno y después el otro. Final: el Golem levanta la vista hacia él | Golem `C4`; jugador `C3` (pierde la confianza) | Crujido de hierro y roce de tierra justo antes de que asome el bloque; viento | Sin corte |
| 16 | 28,5–29,4 (685–705) | Silencio | **Momento firma.** Misma toma (foco: pies del Golem) | **Sube un bloque**, igual que en 6, 7 y 8 | Baja el bloque, se agacha y da un saltito rígido. El mismo bloque se desliza debajo y él cae encima en 29,0. Final: la coronilla del Golem queda a la altura de la cintura del jugador, que tiene los pies a 3 | Golem `C2`, caída `C1`, contacto `C6`; jugador `C6` (revelación) | Un golpe seco de hierro sobre tierra, solo | Corte |
| 17 | 29,4–31,0 (706–745) | "El jugador también contó." | Primer plano del jugador, brazos caídos (foco: ojos) | Frontal, 70 mm, fija | Mira hacia el Golem (`mirar_izq`). Baja la cabeza tres veces, una por bloque, y la sube una. Un parpadeo. Final: `asombro`, echado hacia atrás con los brazos abiertos | `C3` al contar; `C6` al entender (shock) | Viento | Corte |
| 18 | 31,0–32,5 (746–779) | "Le quedaban dos." | La composición del cuadro 1: quien pega a la izquierda, quien recibe a la derecha. Ahora es el Golem, con la amapola en el puño; su bloque y la torre están en la misma línea (foco: puño con flor) | Lateral, 35 mm, algo más lejos, deriva hacia la derecha. Sacudida en el golpe | "Le quedaban": gira el torso y lleva el brazo atrás. En "dos" (31,7) el puño alcanza al jugador, que se tiñe de rojo y sale volando hacia arriba con el cuerpo recto. Corte en seco, con él en el aire | Golem `C1` en el golpe; jugador `C6` antes y `C2` en el vuelo | Impacto de hierro | Bucle: el rojo del jugador enlaza con el del aldeano |

## Pruebas

- **Cuadro 1 sin sonido:** un puño en la nariz de alguien que solo salía de su casa, el aldeano en rojo y un Golem detrás. Se ve qué pasó y quién lo va a cobrar. Hay movimiento desde el primer cuadro.
- **Cierre en seco:** la voz termina en 31,9 y el video en 32,5, con el jugador en el aire. No hay despedida ni pose de espera.
- **Bucle:** el puño del 18 va de izquierda a derecha y tiñe de rojo al jugador; el 1 abre con el mismo gesto y el aldeano en rojo.
- **No repite `test-1.0-mc`:** ni golpe en la nuca, ni carrera con los brazos en alto, ni bloques puestos desde arriba, ni *dolly zoom*, ni objeto suspendido al final (aquí queda en el aire el jugador). El recurso del bucle sí es el mismo, porque lo pide el encargo.

## Lo que se planta y vuelve

- **La cuenta:** la voz dice "tres" en 8,3; los bloques se ponen de uno en uno; el Golem los mira de uno en uno; el jugador los cuenta. "Dos" ya no necesita explicación.
- **El salto con bloque:** se ve tres veces antes de que lo haga el Golem.
- **El mismo golpe:** en el 9 se queda corto. En el 18 es el mismo gesto, un bloque más arriba, y llega.
- **La flor:** baja como burla y vuelve en el puño.

## Subtítulos

Según `assets/subtitulos.json`, arriba a unos 430 px. En los cuadros 8, 9, 15 y 16, la cabeza del jugador queda por debajo de 560 px para no chocar. El remate es solo **"dos"**, en amarillo y más grande.

## Sonido

- Un sonido por acción visible, sin camas en bucle. En el 9 y el 16 hay un solo impacto.
- **Sin música** (decisión del usuario, 2026-12-22): lo que las tablas dicen de música no se aplica. La tensión sube hasta 15,6 s y se corta en seco con el jugador aburrido sobre el tercer bloque. El silencio de la flor queda por falta de pasos y ambiente.
- La última frase entra en 30,96 s, para que el «dos» termine antes del golpe de 31,7. El corte final va cerca del cuadro 773–775, en bucle con el cuadro 1.

## Riesgos para la animación

- **Alcance del brazo del Golem (cuadros 9, 10 y 18):** el brazo es muy largo. Si lo levanta en vertical, a la vista llega al jugador y la regla parece mentira. En el 9 y el 10 no pasa de unos 30° sobre la horizontal y choca con el tercer bloque. En el 18 sube un poco más, para dar en el torso. Se comprueba primero en la lámina.
- **Lectura en el móvil:** revisar la lámina a tamaño de teléfono. La amapola (11 a 14 y 18) y el bloque en la mano (15) tienen que distinguirse sin ampliar.
- **Mano izquierda (cuadros 9 y 15):** en el 9 no puede verse ningún bloque, y en el 15 tiene que quedar claro que sale de detrás del cuerpo y no de la torre.
- **Plantilla del Golem:** `mc_lib.py` todavía no la tiene. Hay que revisar que cabeza y brazos giren enteros y quitar cualquier rasgo que el rig agregue.
- **Brazos cruzados del jugador (cuadro 8):** con brazos rígidos se atraviesan. No se leía: se cambió por las manos a la espalda.
- **Giro del Golem (cuadro 3):** gira hacia el jugador, por el lado corto, y termina en tres cuartos con la cara a la vista.
- **Cámara que sube (cuadros 6 a 8 y 16):** curva de unos 12 cuadros por bloque, sin escalones, para pasar `check_scene.py`.
- **Tinte rojo del aldeano:** es un cambio de material durante unos 10 cuadros, sin sangre ni partículas.
