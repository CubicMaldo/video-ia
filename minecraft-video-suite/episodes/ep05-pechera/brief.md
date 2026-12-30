# Brief: ep05-pechera

Flujo: `_shared/WORKFLOW.md` y `docs/WORKFLOW.md`. Modelo: `episodes/ep04-sift`. Datos del mod: [facts.md](facts.md).

## Estado

Marcar solo cuando el usuario apruebe, con la fecha.

- [ ] Brief y datos
- [x] Historia: guion y [storyboard](boards/storyboard.md) aprobados el 2026-12-27
- [x] Boceto animado (historia y ritmo): v3 aprobado el 2026-12-27; lámina real, con la guarida armada con las piezas del mod
- [x] Lámina: 13 tomas, con la guarida real de su mundo, aprobada el 2026-12-27
- [x] Animación en borrador (visuales sencillos): v2 aprobada el 2026-12-27, `exports/borrador-animacion-v2.mp4` (119,8 s, 12 planos), con los 14 cambios de «Cambios v2»
- [x] Animación v3 aprobada el 2026-12-27: `exports/borrador-animacion-v3.mp4` (mismos 3593 cuadros y cortes), con la ventana nueva y los cambios del 2026-12-27 de «Peticiones y cambios». El timeline sigue con el v2
- [x] Lámina final: el usuario aprobó pasar directo al render de Colab el 2026-12-27
- [x] Borrador limpio en el timeline, con los rótulos: `edit/ep05-pechera.fcproj` (2026-12-27)
- [x] Sonidos de Minecraft y externos: en el timeline y aprobados por el usuario el 2026-12-27 («Apruebo, sigue»)
- [x] Voz: en el timeline (61 frases, `edit/voz.py`), aprobada por el usuario el 2026-12-28 («Apruebo la voz»)
- [ ] Montaje en FilmCraft
- [ ] Render final limpio, en lugar del borrador: Colab lanzado el 2026-12-27 (`blender/render_colab`)
- [ ] Exportar (cuando lo pida)
- [ ] Publicado (fecha, título y enlace)

## Datos

- **Título provisional:** La segunda regla del Sift: la netherite no te salva
- **Nicho / canal:** Minecraft faceless, comedia 3D narrada (`@cubic.tron`).
- **Audiencia:** jugadores de Minecraft que no vieron `ep04-sift` (99,6 % de TikTok llegó por «Para ti»). Quien sí vio `ep04` tiene como premio a Frijol, la cama, «redondo» y el mob de la Ancient City.
- **Trabajo del video:** entretener (historia con misterio, humor seco y mecánica real explicada sin charla técnica).
- **Formato:** Short 1080x1920 a 30 fps, 90–105 s previstos; el borrador v2 dura `119,8 s` (el v1, `103,8 s`), para que quepan las reacciones más lentas.
- **Palabras objetivo:** 335 (±10 %, rango 302–369 palabras; calibrado al ritmo 1,25× de `ep04-sift`: ~205–216 pal/min con pausas cortas de gag/SFX).
- **Idioma y narrador:** español latino, Steve en primera persona. *(Nota TTS: escribir «el Sift» y «netherita» para lectura natural en `es-419-commercial-4`, mientras el rótulo visual usa «NETHERITE NO».)*
- **Tono:** comedia seca, sin jerga de wiki.
- **Tema (una idea):** en el Sift ni la mejor armadura protege; hace falta un encantamiento en la pechera.
- **Promesa / pregunta central:** ¿qué protege de un líquido que ignora la netherita encantada?
- **Hook elegido:** «Ni con netherite encantada sobrevives a este charco.» (hook 1, Contraste). Gancho suelto, fuera de la historia: Steve con netherite completa encantada entra al charco de ichor, sus corazones caen a cero y muere; no ocurre dentro de la trama («Yo no lo sabía») y se responde a mitad del video con el mismo líquido y encuadre, dentro de la guarida.
- **Cierre / Payoff:** Steve decora el patio y el Echo Golem nace a su espalda; en la cama los dos Blubs roncan con el golem visible por la ventana; los ronquidos se cortan, sale el Singer y queda abierto «¿Qué quiere a cambio?».
- **Personajes:** Steve (full netherite encantada en el gancho; casco y pechera de netherite en la historia, pendiente de confirmar), Frijol (`Blub` azul `DEFAULT`), `Stalker` y `Scavenger` (mobs nuevos), un `Dark Sniffer` al fondo, un segundo `Blub` (`MEADOWS`, durazno/turquesa), un `Echo Golem` y el `Singer`.
- **Escenas 3D (Blender):**
  1. Charco del gancho (pradera / borde de Coral Forest, luz viva, `thrive_tide`).
  2. Casa de Steve (cuarto del segundo piso de `ep03`/`ep04`).
  3. Bosque de coral (`Coral Forest`) con charco de ichor y campamento abandonado (bioma nuevo).
  4. Guarida de los Sculkers, en `Corrupted Sift`: pelea, sala de cofres y yunque.
  5. Charco de la guarida a mitad del video (mismo encuadre del cuadro 1) + bosque y claro del reencuentro.
  6. Casa de noche y patio del Overworld.
- **Motion graphics:** rótulo de apertura (`NETHERITE NO`, estilo pixel sin caja sobre el charco), barra de corazones legible en el gancho, en el disparo de alma de la guarida y en la curación a mitad, y nombre `Absorción de almas II` legible en el libro, y texto de cierre sobre el remate (`Comenta FRIJOL · Sigue para ver más`, ≤ 2 s, sincronizado con el CTA hablado).
- **Marca:** `@cubic.tron` (discreta 25–35 % en zona segura).
- **Referencias específicas:** `references/the-sift/`, `references/voxlo-style.md`, `episodes/ep04-sift/`, outliers en `trends/2026-12-26-animacion-outliers.md`.

## Hooks (`script-hooks`)

Imagen común en frame `0–1 s` (sin sonido): luz viva del Sift, Steve en armadura completa de netherite encantada metiéndose al charco irisado mientras sus corazones se vacían en rojo; rótulo pixel **`NETHERITE NO`** sobre el líquido.

| # | Estilo | Hook (<12 palabras) | Pal. |
| :- | :-- | :-- | --: |
| 1 | Contraste | Ni con netherita encantada sobrevives a este charco. | 8 |
| 2 | Error | La mejor armadura de Minecraft no sirve aquí. | 8 |
| 3 | Número de choque | Cinco segundos. Eso duró mi netherita completa aquí. | 8 |
| 4 | Secreto | Este charco de colores ignora toda tu armadura. | 8 |
| 5 | Bucle abierto | Morí con netherita encantada en un charco de colores. | 9 |
| 6 | Promesa | Así logré que este charco me cure en vez de matarme. | 11 |
| 7 | Error | Creí que con netherita ya no me pasaba nada. | 9 |
| 8 | Contraste | Full netherita encantada, y me mató un charquito bonito. | 9 |
| 9 | Bucle abierto | Si entras con netherita a este charco, no sales. | 9 |
| 10 | Secreto | Hay un líquido en Minecraft que borra la netherita. | 9 |

**Top 3:**
- **1 (elegido):** destruye el símbolo más universal de seguridad en Minecraft (*netherita encantada*) contra algo inofensivo (*este charco*) en 2,5 s, funciona para cualquiera que no conozca el Sift y es una regla general que no contradice que Steve no muera en la historia.
- **2:** igual de amplio incluso para jugadores casuales, aunque algo más genérico visualmente que nombrar la netherita y el charco.
- **8:** muy fiel al humor seco del canal (*charquito bonito*), pero suena a que Steve sí murió dentro de la historia y choca con el gancho suelto.

## Arco del episodio (aprobado en `script.md` el 2026-12-27; tiempos del borrador v2)

| Tramo | Tiempo est. | Qué pasa | Cierra | Abre |
| :-- | :-- | :-- | :-- | :-- |
| 1. Gancho | 0:00,0–0:03,8 | Full netherite encantada en el charco → corazones a cero, muerte (`NETHERITE NO`) | — | ¿Qué protege de este líquido? |
| 2. Casa | 0:03,8–0:08,9 | Frijol dejó de roncar; Steve cree que extraña su casa y se equipa | Puente sin contradecir el gancho | ¿Qué le pasa a Frijol? |
| 3. Bosque de coral | 0:08,9–0:22,3 | Volvemos al Sift; Frijol usa el ichor de jacuzzi y Steve se quema con netherita: «segunda regla» | La confianza en la netherita | ¿Cómo se aguanta ese líquido? |
| 4. Campamento | 0:22,3–0:34,3 | Frijol se sienta en el cofre secreto: mapa a una guarida | — | ¿Adónde lleva el mapa? |
| 5. Guarida: pelea | 0:34,3–0:47,5 | La netherite aguanta las garras del Stalker, pero el alma del Scavenger lo deja en `6/10`; Dark Sniffer al fondo | El mapa | ¿Sale de la guarida con vida? |
| 6. Guarida: cofres | 0:47,5–0:57,8 | Tercer cofre: `Absorción de almas II`, sin saber qué hace; se lleva un bloque de soulshale pulida | — | ¿Para qué sirve Absorción de almas? (y el bloque queda plantado) |
| 7. Yunque | 0:57,8–1:07,1 | Encanta la pechera sin saber para qué, con un yunque ruidoso, y huyen | La guarida | ¿Qué hace ese libro? |
| 8. Mitad: caída | 1:07,1–1:26,2 | Perseguido, cae sin querer en un charco de la guarida, se da por muerto y se cura | **El gancho del `0:00`** y el misterio del libro | Steve gana… ¿y Frijol? |
| 9. Frijol huye | 1:26,2–1:30,0 | Frijol sale disparado; Steve teme tener que dejarlo | La celebración | ¿Se queda en el Sift? |
| 10. Otro redondo | 1:30,0–1:41,6 | No extrañaba su casa: extrañaba a otro Blub | **El misterio de Frijol** | ¿Le harán caso? |
| 11. Patio: calabaza | 1:41,6–1:46,4 | Decora con bloque y calabaza; el Echo Golem nace a su espalda sin que lo vea | Para qué era el bloque | ¿Qué hará eso en el patio? |
| 12. Cama | 1:46,4–1:51,6 | Dos Blubs roncando en estéreo y, por la ventana, el golem mirando | El arco de Frijol | ¿Qué quiere el golem? |
| 13. Singer | 1:51,6–1:59,8 | Los dos dejan de roncar; el golem canta y sale el Singer: «¿Qué quiere a cambio?» | Lo que hacía el golem | **¿Qué quiere a cambio?** *(abierta)* |

## Validación de idea y packaging

- **Deseo que satisface:** entretenimiento y curiosidad.
- **Test de 1 oración:** «Ni la netherite encantada te salva de este charco, así que Steve busca lo único que sí mientras averigua qué le pasa a su mascota».
- **Stakes y progresión:** la vida de Steve en el gancho y el daño del charco; campamento → mapa → pelea en la guarida → libro → yunque → caída sin querer en el mismo líquido → revelación de Frijol → Echo Golem y Singer.
- **Packaging (por aprobar):** frame `0–1 s` luminoso (`thrive_tide`), Steve de netherite con brillo de encantamiento hundido en el ichor con corazones bajando a cero y rótulo **`NETHERITE NO`**.
- **3 hipótesis pre-publicación:** quién: jugadores de Minecraft que no conocen el Sift · por qué se quedan en el frame 0: la mejor armadura fallando contra un charco colorido se entiende sin contexto · qué los retiene: la caída en el mismo líquido a mitad del video y la cadena de preguntas (Frijol → mapa → pelea → libro → charco → otro Blub → golem → Singer).
- **Único experimento:** abrir con un gancho suelto de muerte en netherite, contra la caída de `0:00–0:08`. Vara de `ep04-sift`: TikTok ~55 % en `0:08` (caída crítica en `0:01`); YouTube 87,3 % se queda y 96 % → 81 % entre `0:06` y `0:13` (27-dic).
- **Reglas del `ep04` (27-dic):** bosque a la vista antes del `0:08` (en el borrador v2 entra en `0:08,9`: decidir en el montaje si se recorta la casa); serie «Segunda regla del Sift» entendible sola (94,5 % gente nueva); final abierto con el CTA encima. Al publicar, poner este Short como «video relacionado» del `ep04`.
- **CTA (hablado en el guion + escrito sobre el remate, sin pantalla aparte):** «Comenta FRIJOL y sigue para ver más.» (`≤ 2 s`) y corte en seco a `0,25 s`.

## Pendiente antes de pasar a Storyboard / Blender

- Aprobar guion (`script.md`), hook elegido y confirmar si Steve lleva casco + pechera de netherite en la historia (como el diamante de `ep04`) frente a full netherite en el gancho.
- Sitios elegidos en la copia del save (`blender/terreno/`): charco del gancho en `-274 100 -56`, claro en `-262 103 -70`, campamento en `188 97 -292`. La guarida es la real de `New World`, dimensión `the_sift`, en `-563 39 1539`: pasillo de la pelea y charco de la caída en `x -567 a -562, z 1536 a 1565`, y sala de los cofres por la puerta del este. `blender/terreno/recorta.py` la recorta de una copia del save y anota los cambios de la historia: escalera de entrada al sur, charco agrandado a 5 × 5, charco de la sala y charquito del pasillo secos, y manchas de sculk en el pasillo.
- Boceto: el patio es una loma de pasto a la altura del segundo piso (`z = 6`) y la ventana junto a la cama mide 3 × 2,5 bloques. Desde el suelo, la mano del Singer (alcance de 2,7 bloques) no llega al alféizar, que está a 7. Aprobado con la lámina el 2026-12-27.
- Probar en el juego el Echo Golem en el Overworld y cuánto tarda en llamar al Singer (en el video es inmediato).

## Para animar

Lámina aprobada el 2026-12-27 (`boards/lamina-1.jpg` a `-4.jpg`). Las cuatro secuencias están animadas; lo compartido está en `blender/comun.py`. Los cuadros son los del borrador v2. Cadencia `C2`, y `C1` en golpes, carreras y la caída. «Pies» son los cuadros donde resbala Steve: se clavan con `mc_pasos.clava`.

### Unión: borrador v1 (2026-12-27)

- Escena completa, 1–3114: `check_scene.py` sin FALLO ni AVISO, con la cámara de los 13 planos. Mirada entera por hojas de cuadros (uno de cada 3 a 6), no reproducida en tiempo real.
- **Saltos de pose:** `mezcla` hacía que los gestos con claves sueltas saltaran en un cuadro si otra animación tenía una clave por cuadro. Había 81; `superpone` (`mc_mobs.py`), que `comun.py` importa con el nombre `mezcla`, los deja en 23, que son sacudidas del mod, vueltas completas y orejas. Se nota en la pelea del 5 y en los giros del segundo Blub en el 10.
- **Frenazos:** `ruta(…, arranca=, frena=)`. El Stalker del 8 frena echándose atrás (1735–1750) y se asoma en 1757. El Scavenger del 5 y del 8 y el Dark Sniffer también frenan.
- **4:** Steve baja a Frijol hasta el suelo (778); antes lo soltaba a un tercio de bloque.
- **Uniones por mirar:** en 6→7 Steve y Frijol cambian de sitio dentro de la misma sala (elipsis ya vista en la lámina).

### Unión: borrador v2 (2026-12-27)

- Escena completa, 1–3593, en 12 planos: el antiguo 13 es ahora la segunda mitad del 12, sin corte. `check_scene.py` sin FALLO ni AVISO, con el aviso nuevo de giros por el lado largo.
- **Ritmo:** la velocidad media de los gestos de Steve baja de 9,4 a 8,0 grados por cuadro; en `ep04-sift` es 8,2. Cada plano se alargó y se corrieron rótulos, corazones y lámina.

### Charco: planos 1, 8 y 9 (`blender/charco.py`)

- **1 (1–113, gancho):** Steve con netherite completa entra feliz por la derecha, se hunde hasta la cintura y muere en 84. Termina el charco vacío con sus piezas flotando. Charco al sol.
- **8 (2013–2585, guarida):** Steve entra corriendo desde el fondo y mirando atrás; tropieza (2043), el alma le pasa por encima, cae y desaparece (2076). Sale a flote, se despide de Frijol, se cura, flota boca arriba (2410) y termina corriendo hacia la escalera del sur.
- Frijol llega antes que él, espera en la orilla, oye el gorjeo (2262) y sale disparado (2452). El Stalker se asoma (2089) y se va; el Scavenger dispara (2040) y se va. Salen despacio (2110–2260). La cura lleva partículas de poción (2281–2376).
- **9 (2586–2699, bosque):** los dos ya vienen corriendo; Steve para a llamarlo (2639), sigue, y Frijol termina lejos, entre los troncos.
- **Estado (2026-12-27):** los tres planos están animados y pasan `check_scene.py` sin avisos. Falta que el usuario vea el borrador.
- **Unión 7→8:** el 8 empieza con Steve ya corriendo hacia cámara, brazos en alto (`carrera(..., panico=1)`) y mirando atrás; Frijol va un bloque delante y el Stalker y el Scavenger, unos 4 bloques detrás. El 7 termina con esa carrera y esos brazos.
- **Unión 9→10:** Steve termina corriendo de espaldas, con los brazos abajo y cara triste; Frijol, muy por delante, a saltos de 13 cuadros (`brincos`) hacia la derecha. El 10 lo recibe entrando por la izquierda con el mismo salto.
- **Brillo:** desde el yunque solo brilla la pechera, así que el 8 y el 9 usan `encanta(ropa[1:])`. El 10 también.
- **Piezas:** `encanta`, `caidas`, `K.ichor`, `particula`, alma del Scavenger. Nuevas en `comun.py`: `carrera`, `brinco`, `brincos`, `ruta`, `blub`, `gotas`, `ritmo` y `va`; `pocion` (partículas de la cura, en `charco.py`); `poda` (en `charco.py`) quita las lianas que tapan en un solo plano.
- **Pendientes:** ninguno.

### Bosque: planos 3, 4 y 10 (`blender/bosque.py`)

- **3 (267–669):** llegan los dos por el sur, bajando escalones. Frijol se adelanta, espera en el escalón del charco (347), salta (403), cae (416) y termina flotando boca arriba. Steve se golpea la pechera, confiado (465), mete un pie (535), se quema (542), salta atrás (547), brinca a la pata coja (565) y termina en la orilla mirando a cámara, aburrido (635).
- **4 (670–1030, campamento):** Steve revuelve un barril (714) y se mete de cabeza en el otro, pataleando (792–830). Frijol bosteza (759) y se sienta sobre el cofre enterrado (822). Steve sale, lo ve (859), lo levanta (887) y lo deja a un lado (914); Frijol se aparta ofendido. Los barriles se cierran cuando se aparta (761 y 853). Abre el cofre (924), saca el mapa agarrado con la derecha (940), lo pasa a las dos manos al revés (966), lo endereza (985–1003), lo lee y mira a cámara (1024).
- **10 (2700–3049, claro):** Frijol cae por la izquierda (2726), patina y se queda mirando al otro Blub. Se imitan, dan una vuelta cada uno y el otro se le sube encima (2830–2841). Steve entra corriendo por la derecha (2805–2839), jadea y los dos voltean a la vez (2883). Levanta el dedo (2924), señala a cada uno, dice que no (2998) y duda (3036) sin bajarlo.
- **Estado (2026-12-27):** los tres planos están animados y pasan `check_scene.py` sin avisos. Falta que el usuario vea el borrador. En 297 y 327 Steve baja cada escalón de un saltito con los brazos abiertos; el borde del escalón le tapa las piernas y sin gesto parecía hundirse.
- **Unión 2→3:** el 3 abre con los dos ya caminando de espaldas; Frijol, a la izquierda de Steve, a saltos de 13 cuadros.
- **Unión 3→4:** corte a otro lugar. El 4 abre con Steve ya caminando hacia los barriles.
- **Unión 4→5:** Steve termina de pie, con el mapa en las dos manos y mirando a cámara; Frijol, en el suelo, a la izquierda del cuadro. El mapa no sale en el 5.
- **Unión 10→11:** Steve termina con el dedo en alto; Frijol, con el otro Blub encima.
- **Brillo:** sin brillo en el 3 y el 4; en el 10 solo la pechera, `encanta(ropa[1:])`. El 11 también.
- **Piezas:** `carrera`, `brincos`, `ritmo`, `gotas`, `utileria` (barriles), `K.ichor`, mobs `cofre` y `blub_meadows`. Nuevas en `bosque.py`: `puno` y `papel` (el mapa cuelga de la mano), `pisa` (inclina el torso con los pies clavados) y `vuelo` (salto de un punto a otro). `modelo()` de `mc_mobs.py` ordena ahora los huesos de padre a hijo: las patas de `blub_meadows` se quedaban en el suelo al saltar, y eso también arregla el 12.
- **Pendientes:** ninguno.

### Guarida: planos 5, 6 y 7 (`blender/guarida.py`)

- Lugar real: `blender/terreno/recorta.py` anota de dónde sale y qué se cambió. El pasillo mide 6 bloques de ancho: vigilar que los mobs no toquen las paredes.
- **5 (1031–1426):** bajan la escalera del sur. El Stalker salta desde el pasillo de la izquierda (1139), da dos zarpazos (1161 y 1175) y Steve lo vence con tres golpes de espada (1209, 1233 y 1244); humo en 1267. El Scavenger sale por la puerta del fondo (1223) y su alma le pega en 1358. El Dark Sniffer entra por la misma puerta desde 1279. Steve abre los brazos, retándolo (1331), y el alma le quita vida; la segunda (1406–1418) pasa de largo. El alma cruza en 8 cuadros (1350–1358). Steve y Frijol salen de cuadro por la derecha; queda el Scavenger.
- **6 (1427–1734):** Steve ya está ante el altar, quieto en su sitio. Abre dos cofres (1435 y 1475), rompe la cara tallada con el pico de netherite (1508 y 1516), abre el tercero (1523) y lee el libro sin entenderlo (1533–1642). Pica el bloque con el mismo pico (1679 y 1687) y termina abrazándolo. Frijol, al lado.
- **7 (1735–2012):** cae el yunque (1775), 20 cuadros de silencio, golpe (1877) y la pechera brilla. El sculk se enciende (1903), se miran (1933–1967), dan un brinco (1970) y terminan corriendo hacia cámara. El Stalker (1982) y el Scavenger (1992) salen del nicho del norte. Los tres cofres siguen abiertos.
- **Estado (2026-12-27):** los tres planos están animados y pasan `check_scene.py` sin avisos. Falta que el usuario vea el borrador.
- **Unión 4→5:** corte a otro lugar. El 5 abre con Steve de espaldas en lo alto de la escalera, sin mapa y sin brillo; Frijol va un escalón por delante, a la izquierda.
- **Unión 5→6:** salen los dos por la derecha y el 6 abre con Steve ya ante el primer cofre, de espaldas; Frijol, a la derecha del cuadro. La espada solo sale en el 5; el pico, solo en el 6.
- **Unión 6→7:** Steve termina abrazado al bloque y mirando a cámara; el 7 abre con él de frente en la misma sala, sin el bloque en las manos, y Frijol a su izquierda.
- **Unión 7→8:** Steve termina corriendo hacia cámara con los brazos en alto y mirando atrás; Frijol, un bloque delante, y los dos mobs, a unos 3 bloques. El 8 sigue esa carrera desde más lejos.
- **Vida y brillo:** el 5 termina con 6 corazones, los mismos con los que cae en el 8. Desde el yunque brilla solo la pechera, `encanta(ropa[1:])`.
- **Piezas:** `util` (espada o pico en la mano), `rojo`, `humo`, `vis_mob`, `cofre`, `K.burst` (después de `camera`), mobs `stalker`, `scavenger` y `sniffer`. Nuevas en `guarida.py`: `guarida` (losas a media altura), `abre` (quita bloques en un solo plano), `camara` (curva continua que tiembla en los golpes) y `pegado` (un punto que sigue al personaje).
- **Cambio en el lugar:** en el 5 faltan los bloques bajos de los lados de la puerta del fondo, para que el Dark Sniffer pase sin tocar las jambas.
- **Pendientes:** ninguno.

### Casa: planos 2, 11 y 12 (`blender/casa.py`)

- **2 (114–266, cuarto):** Steve, sentado y sin armadura, acerca la oreja a Frijol; 20 cuadros de silencio, Frijol suspira (147–159) y Steve se desinfla. Ve el cofre (172), se levanta, lo abre (207), se pone la pechera (215) y el casco (228), y se la enseña a Frijol con los brazos abiertos (246). Frijol solo mueve una oreja (254) y Steve baja los brazos.
- **11 (3050–3191, patio de noche):** Steve pone el bloque (3064), levanta la calabaza, la encaja encima (3099), le da dos palmadas (3111 y 3117) y se va por la izquierda del cuadro (3133–3147). A su espalda los dos bloques revientan (3139), aparece el Echo Golem sentado y se pone de pie (3147–3159). Termina girando la cabeza hacia donde salió Steve (3182).
- **12 (3192–3348, cuarto):** los dos Blubs roncan boca arriba, uno se infla mientras el otro se vacía; Steve, en el piso, mira a uno, al otro y se tapa las orejas (3248). El ronquido se corta (3280), 20 cuadros quietos, los Blubs se voltean de un brinco (3301–3314) y saltan al banco (3325–3338); Steve se levanta y llega a la ventana (3344).
- **12, segunda parte (3349–3593, ventana):** la cámara se acerca sin corte y llega en 3364. La ventana es real y está cerrada (`VENTANAL` y `_vidrio` de `comun.py`): bloques completos y los paneles de vidrio conectados en una hoja. El bloque que ofrece el Singer queda a 0,27 bloques del vidrio, sin tocarlo. El golem canta con notas (3349–3424) y los Blubs se mecen. El Singer saca una mano (3380) y la otra (3390), asoma la cabeza (3404), se impulsa (3448), sale volando y cae (3462). Camina hasta la ventana (3478–3504), levanta el bloque de alma apartado del cuerpo, contra el fondo oscuro (3512–3527), y ladea la cabeza. Steve mira a los Blubs (3555) y termina acercando la mano. Corte en seco con el CTA encima.
- **Estado (2026-12-27):** los tres planos están animados y pasan `check_scene.py` sin avisos. Falta que el usuario vea el borrador.
- **Unión 1→2:** corte a otro lugar. El 2 abre con Steve ya inclinándose hacia Frijol, sin armadura.
- **Unión 2→3:** Steve termina de pie con casco y pechera, sin brillo y triste. El 3 lo recibe caminando con lo mismo puesto.
- **Unión 10→11:** corte a otro lugar. El 11 abre con Steve ya cargando la soulshale pulida, la misma que abraza al final del 6 (`PULIDA`); la calabaza ya está en el pasto. Solo brilla la pechera.
- **Unión 11→12:** el golem no cambia de sitio (`GOLEM`) y mira hacia la casa. Steve ya está sin armadura.
- **Dentro del 12:** toma única; Steve queda en `VENTANA` con `APOYADO` y los Blubs en `MIRAN` mientras la cámara llega.
- **Final:** el Singer sigue ofreciendo el bloque hasta 3593 y nadie lo toma.
- **Piezas:** `utileria`, `K.burst`, `K._de_ichor` (notas), mobs `cofre`, `echo_golem`, `singer` y `blub_meadows`. Nuevas en `casa.py`: `sienta` (sentado en el suelo), `ronquido` y `despierta` (Blub dormido boca arriba) y `singer` (animación del mod con el tiempo repartido a mano).
- **Cambios en lo compartido:** `casa()` de `comun.py` llama `terreno` a la casa y a la loma, así `check_scene.py` revisa los choques, y apaga la sombra translúcida del agua y los vidrios. `clava` de `mc_pasos.py` acepta la altura del suelo (`piso`). Los planos de otras secuencias se ven igual.
- **Pendientes:** probar en el juego el Echo Golem (ver `facts.md`).

## Cambios v2

Lista del usuario al borrador v1 (2026-12-27), aplicada en el v2. Entre comillas, lo que pidió; después, dónde estaba en el v1 (segundos y cuadros del v1). La casilla marca que se vio bien en el render del v2; el visto bueno es del usuario.

**Todo el video**

- [x] «Suavizar curvas de animación (ease-in/out)».
- [x] «Reacciones de Steve: reducir velocidad; se sienten robóticas y apresuradas en comparación con entregas anteriores». Comparar con cuántos cuadros duran las reacciones de `ep04-sift` antes de tocar los tiempos. Si no caben, alargar el plano y decirle cuánto crece el video (hoy, 103,8 s).

**Casa (`casa.py`, `comun.py`)**

- [x] **2, 0:06:** «eliminar el screen shake cuando Steve se pone el casco». Es el `(198, .004)` de `camara(2, …)`.
- [x] **12→13, 1:36:** «eliminar el corte; acercar la cámara continuamente hasta la posición inicial de la siguiente toma». El 12 termina en (-9,1, -12, 8,6) con lente 22 y el 13 abre en (-10,1, -11,6, 8,3) con lente 32. Steve y los Blubs ya coinciden; hay que hacer coincidir también al golem, que en 2881 pasa de quieto a cantar, y las luces.
- [x] **12 y 13, ventana:** «corregir los bloques deformados/estrechados en los bordes; usar bloques completos». Son las tablas `marco` de `casa()`, de 0,15 bloques de grueso. Ajustar el hueco (`VANO`) a la cuadrícula y revisar que el Singer, el golem y las miradas sigan quedando dentro.
- [x] **13, mob final:** «mover al mob (o su mano) para mostrar claramente el objeto que sostiene, sin cambiar la cámara». Desde 3048 el bloque de alma queda delante del cuerpo del Singer, pegado a la cabeza de Steve y casi del mismo color que el cuerpo.

**Bosque (`bosque.py`)**

- [x] **3, 0:10:** «corregir el giro extraño/brusco de Steve». Entre 326 y 331 da casi una vuelta entera: `carrera` termina en -175° y `presume` empieza en 180°. Va por el lado corto.
- [x] **4, 0:22:** «restaurar la textura cerrada de los barriles cuando Steve se aleja». Hoy quedan abiertos hasta 825. El primero se cierra hacia 657 y el segundo, hacia 730.
- [x] **4, 0:26:** «el mapa flota hacia las manos; que Steve lo agarre de forma natural, lo sostenga y lo observe bien». El mapa va solo de (−1,3, −1,4) a las manos en 792–800. Colgarlo de la mano desde que la mete en el cofre, y dar más tiempo a mirarlo (800–825).

**Guarida (`guarida.py`)**

- [x] **5, 0:32:** «aumentar la velocidad de la bala». Confirmado por el usuario: es el alma del Scavenger que sale en 0:36 y le pega en 0:37 (1104–1130, 26 cuadros para 5 bloques), y también la segunda (1152–1176). Si llega antes, adelantar el golpe, el rojo y los corazones. Igualar la del 8 (1706–1730, `charco.py`).
- [x] **6, bloque:** «Steve debe usar un pico de netherite al tomar/picar el bloque». Golpes en 1395 y 1403, hoy con la mano vacía. Propuesta: el mismo pico para la cara tallada (1252 y 1260), y guardarlo antes de abrazar el bloque (1408).

**Charco (`charco.py`)**

- [x] **8, 0:57:** «reducir la velocidad de salida de los mobs (se van demasiado rápido)». Se van en 0:59–1:02 (Stalker 1789–1862, Scavenger 1793–1862). El Stalker va a unos 0,25 bloques por cuadro. Alargar la salida y bajar `walk` en la misma proporción para que no resbale; revisar que no estorben a Steve, que se despide desde 1836.
- [x] **8, cura:** «añadir partículas de poción cuando Steve se regenera». Planas, con los sprites `effect_*` del juego, mientras se llenan los corazones (desde 1937).
- [x] **8, flotación:** «movimiento más ondulante y desplazar a Steve un poco hacia la cámara para que no choque con los bloques del borde». Es `boya` (2052–2108): va en y = −0,1 y la cámara está hacia −y. Mover con él la entrada (2046) y la salida (2112–2124).

**Encontrado al buscar el mismo defecto del 0:10 (no lo pidió)**

- [x] Frijol también gira por el lado largo en el 4 (668–680, de 178° a −80°) y en el 5 (932–938, de 165° a −70°).
- [x] Añadir a `check_scene.py` un aviso de giro por el lado largo, probado contra el v1: no avisó del 326–331, y tampoco se vio en la revisión de la unión.

## Voz guía

- Toma en uso, duración y texto: *(se genera en el bloque de sonido, 7b, tras aprobar el borrador animado)*
- Qué cambiar cuando entre la voz definitiva:

## Peticiones y cambios

| Etapa | Qué pidió | Qué se hizo | Dónde quedó |
| :-- | :-- | :-- | :-- |
| Idea (2026-12-26) | Conseguir la armadura, explicar de forma sutil el encantamiento, presentar otro mob y bioma | Cadena campamento → mapa → guarida → libro | Arco del episodio |
| Idea (2026-12-26) | Que el gancho no atraiga solo a quien vio el anterior | Gancho con netherite, entendible sin conocer el Sift | «Hooks» y «Datos» |
| Idea (2026-12-26) | Gancho que no ocurra en el video; a mitad se tira con el encantamiento y se cura; historia alternativa antes y después que abra y cierre preguntas y deje una abierta fuera del charco | Arco con Frijol, Pollinator, segundo Blub y Singer en el patio | «Arco del episodio» |
| Brief (2026-12-26) | «no escribas el guion aun solo dejalo hasta el brief y datos» | Solo brief y datos; `script.md` quedó en blanco | «Estado» |
| Guion (2026-12-26) | «en este video en el script si quiero cta ya todo eso tambien esta documentado» | Añadido CTA directo hablado y escrito sobre el remate final (`Comenta REDONDO y sigue para ver más.`, ≤ 2 s, corte en seco) en `script.md` y `brief.md` | `script.md`, `brief.md` |
| Guion (2026-12-27) | Quitar el Pollinator (Antigravity lo había devuelto) | Fuera; la vida se pierde al caer al ichor en la pelea | `brief.md`, `script.md`, `facts.md` |
| Guion (2026-12-27) | Antes del charco van a la estructura y pelean | Pelea con Stalkers y Scavengers, Dark Sniffer al fondo | `brief.md`, `script.md`, `facts.md` |
| Guion (2026-12-27) | Final con Echo Golem, como en el mod | Bloque de soulshale pulida + calabaza → golem → Singer | `brief.md`, `script.md`, `facts.md` |
| Guion (2026-12-27) | Aplicar lo aprendido del `ep04`: casa más corta | Bosque antes del `0:08` y «Segunda regla del Sift» | `brief.md`, `script.md`, `facts.md` |
| Guion (2026-12-27) | No caer al ichor en la pelea (no sobreviviría); que caiga ya encantado y la sorpresa sea que se cura; nombrar el libro | La vida la quita un alma del Scavenger; encanta sin saber para qué y luego tropieza en el charco; «Absorción de almas» en voz y pantalla | `brief.md`, `script.md`, `facts.md` |
| Guion (2026-12-27) | El corte a los Blubs dormidos puede parecer el final | El golem nace antes de la cama y se ve por la ventana; los ronquidos se cortan | `brief.md`, `script.md` |
| Boceto v1 (2026-12-27) | Un mob de la guarida se veía muy pequeño para lo que mide | Stalker y Scavenger al tamaño del mod, que los dibuja a escala 2 (2,4 y 1,5 bloques); pelea reajustada | `tools/blender/mc_mobs.py`, `exports/boceto-v2.mp4` |
| Boceto v2 (2026-12-27) | Que caiga en un lago de la propia estructura: más sorpresa y mejor continuidad | La caída y la cura pasan al charco de la guarida; el gancho sigue en el charco al sol; dos frases de voz cambian («un charco de ese líquido», «hacia la salida») | `script.md`, `boards/storyboard.md`, `exports/boceto-v3.mp4` |
| Boceto v2 (2026-12-27) | El Scavenger es hostil: tiene que haber pelea | Steve vence al Stalker con la espada; el Scavenger dispara dos veces; otro Stalker y el Scavenger lo persiguen hasta la caída | `boards/storyboard.md`, `exports/boceto-v3.mp4` |
| Boceto v3 (2026-12-27) | Aprobado; lámina real, con la guarida armada con las piezas del mod | Lámina de 13 tomas, en espera de aprobación. Al animar: clavar los pies de Steve en las tomas 2, 4, 5, 8, 9 y 11, y apartar a Frijol del tronco en 2298–2302 | `boards/lamina-1.jpg` a `-4.jpg` |
| Lámina (2026-12-27) | Revisar las texturas de la guarida y del bloque que coge Steve | Faltaban los cristales de ichor (los quitaba el filtro del líquido) y ya salen; el bloque es soulshale pulida del altar de la sala, no uno añadido | `tools/blender/mc_sift.py`, `blender/guarida.py`, `boards/lamina-2.jpg` |
| Lámina (2026-12-27) | La escalera de soulshale pulida se ve rara | La textura giraba con el bloque; ahora queda fija al mundo como en el juego (`uvlock`), en todas las escaleras | `tools/blender/mc_world.py`, `boards/lamina-2.jpg` |
| Lámina (2026-12-27) | La escalera aún está rara | Se quitó la escalera suelta sobre el altar y cada cara de la soulshale se oscurece según hacia dónde mira, como en el juego | `blender/comun.py` (`sombra_del_juego`), `blender/terreno/recorta.py`, `boards/lamina-2.jpg` |
| Lámina (2026-12-27) | Los tres cofres van en el altar, como en el mod | Uno a cada lado de la cara tallada y el del libro escondido detrás; Steve la rompe. Toma 6 rehecha sin caminata | `blender/guarida.py`, `blender/terreno/recorta.py`, `boards/lamina-2.jpg` |
| Lámina (2026-12-27) | Usar la guarida generada en su mundo (`-563 39 1539`), con los cambios que pida la historia | Tomas 5 a 8 dentro de la guarida real; el Scavenger y el Dark Sniffer salen por la puerta de la sala del tesoro; la caída es en el charco junto a esa puerta | `blender/terreno/recorta.py`, `blender/guarida.py`, `blender/charco.py`, `boards/lamina-2.jpg` |
| Lámina (2026-12-27) | «aprobado storyboard, pasar a animacion.» (dicho en la sesión principal) | Lámina aprobada; la animación sigue en sesiones nuevas, una por secuencia | «Estado» y «Para animar» de este brief |
| Borrador v1 (2026-12-27) | 14 cambios: suavizar y frenar reacciones, giro del 0:10, barriles, mapa, bala, salida de los mobs, pico, partículas de cura, flotación, ventana, objeto del Singer y 12→13 sin corte | Aplicados los 14 en el v2 (103,8 → 119,8 s), más los giros de Frijol y uno de Steve en el 6; aviso nuevo de giros en `check_scene.py` | «Cambios v2», `exports/borrador-animacion-v2.mp4` |
| Borrador v2 (2026-12-27) | «aprobado, sigamos con sonidos en filmcraft» (dicho en la sesión principal) | Animación cerrada; se abre el bloque de sonido sobre el borrador | «Estado» |
| Sonidos (2026-12-27) | Sonidos del juego y externos juntos, antes que la voz | 545 clips del juego y del mod y 103 externos de uso libre, sueltos. Sin música. Sin fondo del yunque a la carrera, en el charco hasta la cura y al cortarse los ronquidos. El golem canta las ocho notas del `ep04`. No hay grillos libres en la biblioteca: el patio lleva viento | `edit/sfx_minecraft.py`, `edit/sfx_externos.py`, `edit/ep05-pechera.fcproj` |
| Sonidos, charco (2026-12-27) | «hay que mejorar el diseño de sonido desde 00:01:15:18 hasta 00:01:26:04» | Rehecho solo ese tramo: el charco zumba mientras cura, cada corazón sube una nota del mismo acorde, la magia se corta cuando Steve nota que Frijol se fue y sale empapado, con cada pisada mojada. Se respetan los dos roces de lana que quitó en 0:57 | `edit/sfx_minecraft.py`, `edit/sfx_externos.py`, `edit/ep05-pechera.fcproj` |
| Sonidos, Singer (2026-12-27) | «no vuelvas a usar minecraft player breath sound. mejora tambien el diseño de sonido de : 00:01:51:22 - 00:01:55:06» | Fuera las ocho respiraciones. El golem canta en notas sueltas con el cuerpo marcando el compás; cada asomo del Singer tiene su golpe de tierra, se agacha casi en silencio y salta | `edit/sfx_minecraft.py`, `edit/sfx_externos.py`, `edit/ep05-pechera.fcproj` |
| Voz (2026-12-28) | «Sí, genera la voz», con los seis recortes propuestos | 356 palabras; cada frase en el cuadro de su acción, a 1,25× y sin respiraciones; los sonidos bajan bajo la voz | `script.md`, `edit/guion.txt`, `edit/voz.py`, `edit/voice.wav` |
| Ventana de la casa (2026-12-27) | «pon una ventana real, decorada, bloques full no half blocks»; los paneles de vidrio se pueden conectar para ver mejor | Marco y pilares de abeto descortezado, viga de roble oscuro, faroles y azaleas en flor por fuera, tulipán por dentro y vidrio conectado de 3 × 3. Fuera los restos de escaleras y losas que dejó el hueco. Sale en los planos 2, 11 y 12; la animación no cambia. El borrador del timeline todavía lleva la ventana anterior | `blender/comun.py` |
| Borrador v2, humo (2026-12-27) | «en 0:42 las particulas de muerte del mob desaparecen de la nada» | `humo` como en el juego: 20 nubes, cada una pasa de `generic_7` a `generic_0` y dura lo suyo; la última acaba a los 2,7 s (en el juego, hasta 4). También cambia el humo del plano 1. Las gotas grandes de los planos 1, 3 y 8 se cortaban igual en el aire: ahora siguen hasta caer. Aviso nuevo en `check_scene.py` | `blender/comun.py` (`humo`, `gotas`, `apaga`) |
| Borrador v2, Singer (2026-12-27) | «cuando sale el singer deberian salir sus particulas del piso» | Trozos de tierra y pasto que saltan mientras sale (3376–3436) y más con cada mano, la cabeza, el salto y la caída; quedan en el suelo y se deshacen. El mod suelta trozos del bloque del suelo solo dentro del Sift, y fuera, otra partícula suya (`sift_parallax`); aquí son tierra y pasto y saltan más alto que en el juego, para que se vean sobre el alféizar | `blender/comun.py` (`terrones`), `blender/casa.py` (`c12`) |
| Borrador v2, guion (2026-12-27) | «cambiar en el script a decir "era el mob que vi en la ancient city" no un señor alto» | «Y del suelo salió alguien. Era el mob que vi en la Ancient City.» Son 7 palabras más (369). Desde que se cortan los ronquidos hay 10,2 s y se hablan unos 8,3 s | `script.md`, `boards/storyboard.md`, `boards/lamina.json` |
| Borrador v2, pie en el ichor (2026-12-27) | «su pierna se separa mucho de su cuerpo, puede hacerlo pero no tanto, adapta como su cuerpo de acomoda para hacerlo» | Zancada: baja la cadera, la pierna de apoyo queda atrás, el torso compensa y abre los brazos. La pierna sale de la cadera y el pie entra 11 cm en el líquido. Mismos cuadros | `blender/bosque.py` (`pie` y `quema` de `c03`) |
| Borrador v3 (2026-12-27) | «Aprobado, lánzalo» | Render final en Colab. La prueba previa con el look final mostró una mota gigante en 0:17 y el patio desenfocado en el 12: `motas` ya quita las que pasan a menos de 1,1 bloques de la cámara y el 12 lleva `desenfoque=5.6` | `tools/blender/mc_look.py`, `AJUSTES` en `blender/comun.py`, `qa/look-final.jpg` |
| Look final (2026-12-27) | «hay que iluminar mas cuando steve mete el pie al agua, se ve muy poco el» | Sol más alto en el 3, que los árboles tapaban, y luz cálida de frente solo para los personajes en el 3, el 4 y la entrada del 5; más foco en el 9 | `AJUSTES` en `blender/comun.py`, `qa/luz-ichor.jpg`, `qa/luz-otros-planos.jpg` |
| Look final (2026-12-28) | «revisa la iluminacion en 740 y tambien […] la estructura pues steve se ve iluminado el pero lo demas no» | El corte del barril era un rayo de sol que lo atravesaba: ahora nacen por encima de lo que tocan. Toda la guarida con más luz ambiental (`PENUMBRA`) y la de Steve más baja. Sin reflejo del sol en el 9 | `AJUSTES` en `blender/comun.py`, `haces()` en `mc_look.py`, `qa/luz-guarida.jpg` |
| Render final T4 (2026-12-28) | «me fui a dormir y no lo dejaste corriendo» | Montado con dos defectos y corregidos después: en el 8 el foco sigue a Steve desde 2500 (`sigue`), y sin reflejos blancos en la armadura en el 1, 3, 4, 5 y 8 (`MATE`, `sol_brillo=0`). Repetido 1-2585 en Colab y montado; el render previo quedó en `exports/ep05-pechera-render-anterior.mp4` | `AJUSTES` en `blender/comun.py`, `_acompana()` en `tools/blender/mc_look.py` |
| Render final T4 (2026-12-28) | «hay que corregir los skulck sensors que se ven asi» | Eran láminas celestes lisas puestas a mano. Ahora el sensor cambia a su modelo `active` del juego, con luz propia (`luce`); el 7 también va sin reflejos blancos. Repetido y montado | `c07` en `blender/guarida.py`, `luce()` en `blender/comun.py` |

## Pendiente de montaje (2026-12-28)

**1. Entrada y salida de los corazones (hecho 2026-12-28, falta que el usuario la vea).** Pedido del usuario: «a los efectos de corazones cuando aparecen (no en el inicio) ponles efectos de bezier curva un poco antes y un poco despues para salir y aparecer en escena. lo hice como ejemplo unicamente hazlo mas polished y cuidado para que tenga un mejor acabado».

- Un clip por aparición en la pista Rótulos, con keyframes bézier de `position` (Motion), editables en FilmCraft. Clips: 0–124, 509–628, 1324–1437, 2110–2433.
- Siendo `s` y `e` el principio y el fin de la aparición: entra con y 600 (`s-11`) → 978 (`s`) → 954 (`s+4`) → 960 (`s+8`); sale con 960 (`e-5`) → 978 (`e`) → 600 (`e+10`). La del inicio no tiene entrada. En la primera y la tercera, la salida cruza el corte.
- `edit/corazones.py` añade `VIAJE` cuadros quietos a cada lado y una ola de 1 píxel de juego al aterrizar (`OLA`); `edit/textos.py` toma los rangos de ahí. Si cambian los `TRAMOS`, hay que volver a colocar clips y keyframes.
- Clip de prueba: `exports/prueba-corazones-bezier.mp4`. Antes del cambio: `edit/_backups/ep05-pechera_antes-de-animar-corazones.fcproj` y `edit/_backups/corazones-sin-animar/`; el ejemplo del usuario, `ep05-pechera_tu-ejemplo-bezier.fcproj`.

**2. Render final.** Cuando Colab termine y el usuario confirme que la edición está cerrada (aún no contestó): guardar y cerrar FilmCraft, `python tools\mc_shots.py episodes\ep05-pechera limpio` y volver a abrirlo.
