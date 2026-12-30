# Brief: ep04-sift

Flujo: `_shared/WORKFLOW.md` y `docs/WORKFLOW.md`. Modelo: `episodes/test-1.0-mc`.

## Estado

Marcar solo cuando el usuario apruebe, con la fecha.

- [x] Historia (guion y storyboard escrito), 2026-12-23
- [x] Lámina, 2026-12-24
- [x] Animación en borrador (visuales sencillos), 2026-12-24: `exports/borrador-animacion-v8.mp4`, 3135 cuadros
- [ ] Lámina final (look y calidad máxima); con el sí se lanza Colab
- [x] Borrador limpio en el timeline, con voz y guion, 2026-12-24
- [x] Sonidos de Minecraft, 2026-12-25
- [x] Sonidos externos, sin música, 2026-12-25
- [x] Montaje en FilmCraft, 2026-12-25
- [x] Render final limpio, en lugar del borrador, 2026-12-25
- [x] Exportar, 2026-12-25: `exports/ep04-sift_youtube.mp4`
- [x] Publicado: 2026-12-25 (según `retention-tracker.csv`; falta título usado y enlace)

## Datos

- **Título provisional:** La primera regla de The Sift
- **Nicho / canal:** Minecraft faceless, comedia 3D narrada (@cubic.tron).
- **Audiencia:** jugadores de Minecraft y gente que no ha oído hablar de The Sift.
- **Trabajo del video:** entretener. Prueba del formato largo en Blender.
- **Formato:** Short 1080x1920 a 30 fps (norma de la suite desde 2026-12-23; el storyboard se escribió a 24), ~88 s (85 s pedidos, más el ritual).
- **Palabras objetivo:** 225 (±10 %), 170–190 por minuto hablado.
- **Idioma y narrador:** español latino, Steve en primera persona, voz seca.
- **Tema (una idea):** en The Sift lo bonito es lo peligroso, y lo más bonito que hay es un Blub.
- **Hook elegido:** «Primera regla de The Sift: lo bonito te mata.» (hook 1)
- **Cierre / Payoff:** el Blub termina en la cama de Steve y Steve en el suelo.
- **Personajes:** Steve, un Blub y un Dark Sniffer y el Singer (del mod; aprobados con la historia el 2026-12-23). Steve lleva pechera y casco de diamante..
- **Escenarios:**
  1. Coral Meadow de día: hierba rosa, cielo turquesa, charcos de ichor.
  2. La misma pradera de noche, con refugio.
  3. Cueva corrupta (referencia `references/the-sift/mod-mielon/7.webp`).
  4. Casa de Steve (solo el final).
  5. Ciudad Antigua con el ritual del portal (5–14 s).
- **Sitios del save `sift-ep04`** (instancia `mc-explainer-film`): pradera en -98 104 -27; portal principal en x -96, y 96–127, z -16 a 15; cueva corrupta en 221 109 -125 (Dark Sniffers cerca de 217 105 -171). Portal de la Ciudad Antigua en 974 -42 -735 (Overworld), ya abierto y guardado.
- **Texturas:** Bare Bones, como el resto del canal (decisión propuesta).
- **Marca:** `@cubic.tron`.
- **Referencias:** `references/the-sift/mod-mielon/` (1–4 estilo vanilla, 5–6 estilo Bare Bones), `references/voxlo-style.md`.

## Hooks

Imagen común: la mano de Steve a un dedo de un charco irisado.

| # | Estilo | Hook |
| :- | :-- | :-- |
| 1 | Error | Primera regla de The Sift: lo bonito te mata. |
| 2 | Contraste | El lugar más lindo de Minecraft quiere matarme. |
| 3 | Número | Llevo un día en The Sift. Casi muero seis veces. |
| 4 | Secreto | Nadie te dice qué es ese charco de colores. |
| 5 | Bucle abierto | Quise abandonar a un Blub. Fue un error. |
| 6 | Promesa | Así se sobrevive una noche en The Sift. |
| 7 | Bucle abierto | Desde que llegué, algo me sigue. |
| 8 | Contraste | Es chiquito, azul y come cosas enormes. |
| 9 | Error | No adoptes nada en The Sift. |
| 10 | Secreto | Mi mascota no me quiere contar qué comió. |

**Top 3:** 1 (regla completa en 3 s y paga al final), 5 (conflicto claro, adelanta el personaje) y 7 (misterio, sin la regla).

## Voz guía

Texto en `edit/guion.txt`. `edit/voz.py` lleva el cuadro y la toma de cada frase, y monta `edit/voice.wav`, que dura lo mismo que el video; los tiempos quedan en `edit/voz.json`. Voz `es-419-commercial-4`, a 1,25x; el tono sube solo con la velocidad, sin tono añadido. La versión del 23 está en `edit/_backups/`.

## Para animar

Primera lámina aprobada el 2026-12-24 (`boards/lamina.jpg`); la historia cambió después.

- Plano 21: resuelto el 2026-12-24; la cámara abre hasta el corte y `check_scene.py` ya no avisa.
- El borrador v2 (94 s, 18 tomas) rehace del plano 5 al 16 por la petición de coherencia; la lámina nueva por tomas está en `boards/lamina-1.jpg` y siguientes. Código partido por secuencias en `blender/` (`inicio`, `charco`, `refugio`, `amistad`, `cueva`, `final`); `SOLO=6,8` construye solo esos planos.
- El look de tráiler ya está en `blender/shots.py` (`K.activa`), pero `lamina` y `borrador` salen sencillos a propósito: solo se ve en `lamina-final` y `colab` («Sencillo mientras se crea, máximo al aprobar» en `docs/WORKFLOW.md`).

## Peticiones y cambios

| Etapa | Qué pidió | Qué se hizo | Dónde quedó |
| :-- | :-- | :-- | :-- |
| Historia (2026-12-22) | The Sift es el tema y la historia se plantea desde dentro; la del pueblo se guarda para otro video, como bucle | Historia nueva; la anterior queda en `episodes/ep04-dos-bloques` | `script.md`, `boards/storyboard.md` |
| Historia (2026-12-22) | Se usará el mod del Sift, con texturas vanilla y Bare Bones | Fotos en `references/the-sift/mod-mielon/`; propuesta: Bare Bones | Este brief |
| Sonido (2026-12-22) | «usaremos del propio mod» | Los sonidos de mobs y ambiente salen del `.jar` 2.0.6 (`~/Downloads/mielon-s-the-sift-2.0.6-mc26.3-fabric.jar`); parte viene de Minecraft Dungeons II, según su página | Bloque de sonido |
| Lámina (2026-12-23) | El terreno debe ser realista, parecido al del juego: generado por el mod, no armado a mano; entregó el pack «Bare Sift v2.0» | Pack en `assets/texturepacks/BareSift/`. Sin exportador con soporte confirmado para 26.3 con mods: se leerá el save con un conversor propio | `tools/blender/`, al empezar la lámina |
| Historia (2026-12-23) | Cruzar el portal de la Ciudad Antigua para entrar al Sift; ya dentro, todo de Minecraft normal y del mod, sin Dungeons | Plano 2b del portal; la salida es el portal principal de la pradera en lugar de la grieta | `script.md`, `boards/storyboard.md` |
| Historia (2026-12-23) | «lo interesante» de Corrupted Sift se genera bajo tierra; fuera solo hay parches de sculk | La escena del Dark Sniffer pasa a la cueva | `script.md`, `boards/storyboard.md` |
| Historia (2026-12-23) | No es una caída: es una entrada muy abierta a una montaña hueca con el bioma corrupto dentro y, por lo general, otro encima | Steve entra caminando | `script.md`, `boards/storyboard.md` |
| Historia (2026-12-23) | Mostrar muy brevemente el ritual del portal (fotos 9–13) | Planos 2b, 2c y 2d; fuera la frase de la manzana | `script.md`, `boards/storyboard.md` |
| Animación (2026-12-23) | Los mobs del mod se animan tomando como referencia el código del mod | Anotado en `docs/WORKFLOW.md`; en el `.jar`, `assets/the_sift/geckolib/` trae animaciones en JSON; el resto está en las clases `BlubModel`, `SonorousBeamRenderer` y `SiftPortalRenderer` (clases de Java 25: el `javap` 24 instalado solo las lee bajando la versión en una copia) | Bloque de animación |
| Animación (2026-12-23) | Cielo (skybox) y niebla del propio mod; las capturas llevan visión nocturna salvo la 18; fiel al juego, pero con buena visibilidad en lo oscuro | Anotado en «Dirección» del storyboard; referencias 17 (cielo) y 18 (cueva sin visión nocturna) | `boards/storyboard.md` |
| Animación (2026-12-23) | No hay día y noche sino tres mareas; tomarlas del mod | Orden y colores leídos del `.jar`; reparto por planos en «Dirección». La voz vuelve a «el cielo es turquesa» (thrive) | `boards/storyboard.md`, `script.md` |
| Historia (2026-12-23) | «apruebo historia, arranca con la animacion en su subsesion» | Historia aprobada, con Blub, Dark Sniffer y Singer | «Estado» y «Datos» de este brief |
| Animación (2026-12-23) | «la casa de steve puedes tomar el modelo anterior del episodio 03 memoria puerta y usarlo para la casa del final» | El cuadro 18 usa una copia de `house_world_optimized.blend`; `ep03` no se toca | `boards/storyboard.md`, `blender/` |
| Animación (2026-12-23) | «quiero que steve lleve puesto una pechera y un casco de diamante, su equipacion que sea de diamante digamos los items que saque» | Casco y pechera en todo el video, sin pantalón ni botas; lo que saque y exista en diamante, en diamante (pala del cuadro 13) | `boards/storyboard.md`, `tools/blender/` |
| Voz (2026-12-23) | Que la animación no dependa de esta voz: la subirá de tono y de velocidad. Más espontánea, con entonación y frases que entran un poco antes o después, sin caer en «voz slop» | Se genera por frases con `edit/voz.py` (pausas desiguales y 6 solapes); frases sueltas en `edit/capas/`; muestra a +2 semitonos y 1,08x | `edit/voz.py` |
| Voz (2026-12-23) | «usaremos la misma voz de los otros episodios pero (…) mas velocidad y un poquito mas de pitch como ya esta»; «no quiero perder tiempo de la animacion ni el script (…) la voz sera para despues» | Voz `es-419-commercial-4`, más rápida y algo más aguda; se cierra después. Los planos se miden con el ritmo rápido | `blender/shots.py` |
| Animación (2026-12-23) | «en la casa ya hay una cama, en el segundo piso hay un cuarto bueno para usar» | El 18 usa la cama roja del cuarto del segundo piso | `blender/shots.py` (`c18`) |
| Animación (2026-12-23) | «las particulas de este nicho me gustaria que sean planas» | Cuadritos planos que miran a la cámara, en todo el nicho | `tools/blender/mc_particulas.py`, regla 14 de `AGENTS.md` |
| Lámina (2026-12-23) | «la posicion de 2c mantenerla desde 2b, hacer zoom y dejarlo como secuencia seguida» | 2b y 2c son una toma con la cámara quieta | `blender/shots.py` (`c21`) |
| Lámina (2026-12-23) | «mejora la postura de la lamina 6 se ve rara, dejaria 6 y 7 como una sola secuencia» | Torso inclinado con las piernas a plomo; una sola toma | `blender/shots.py` (`c06`) |
| Lámina (2026-12-23) | «ajusta el liquido de the sift a usar la textura y material in game de las texturas barebone» | Textura animada de Bare Sift, una repetición cada 16 bloques, translúcida, con los copos del mod | `tools/blender/mc_sift.py` (`ichor_material`) |
| Lámina (2026-12-23) | «en 11 ajustas la posicion de sentado a sr mas parecida a minecraft normal» | Pose de montado del juego: piernas al frente y abiertas | `blender/shots.py` (`MONTADO`) |
| Lámina (2026-12-23) | Captura marcada: la boca del Sniffer se abre por la línea del pico, no bajo la nariz | Pico partido en esa línea; la nariz queda cerrada (13 y 14) | `tools/blender/mc_mobs.py` (`mandibula`) |
| Lámina (2026-12-23) | «dame una captura mas abierta de donde esta acostado el jugador en lamina 18» | El cuadro 18 deja el cenital cerrado; encuadre definitivo en la fila del recorte verde | `blender/shots.py` (`c18`) |
| Lámina (2026-12-23) | «el singer sale desde el piso del medio del portal, ver esa secuencia en el codigo del propio mod» | Centro del piso del portal y animación `appear` del mod, acelerada de 7,4 s a 4 s para que quepa | `blender/shots.py` (`c21`) |
| Lámina (2026-12-23) | «cambia la manzana del inicio por una manzana dorada» | Manzana dorada de Bare Bones, con llamas y humo al quemarse | `blender/shots.py` (`c01`) |
| Lámina (2026-12-23) | Steve agachado en 1 y 2 como en la imagen; que se vean la manzana, la postura y el texto sin taparse | Según la segunda imagen: pierna de adelante a plomo y la otra hacia atrás, las dos asomando del pecho, sin doblar rodillas; cámara más abierta y rótulo sobre el charco | `blender/shots.py` (`cuclillas`, `c01`) |
| Lámina (2026-12-23) | 18: encuadre marcado en verde y sin las trampillas del pie de la cama | Mismo recorte desde la esquina; las tres trampillas se quitan solo en este episodio | `blender/shots.py` (`casa`, `c18`) |
| Lámina (2026-12-23) | «steve estara moviendose acostado como si no pudiese dormir» | Se voltea a un lado, al otro y se rinde; el plano pasa de 1,5 a 3 s | `boards/storyboard.md`, `blender/shots.py` (`c18`) |
| Lámina (2026-12-24) | Look más cercano a los tráileres oficiales, y crear con visuales sencillos hasta aprobar: «aplicar a ep4 el de trabajo» | Situación por plano, rayos que emiten y partículas del juego. Lámina rehecha en sencillo; al aprobarse el borrador se propone `lamina-final`, y Colab corre mientras se edita | `blender/shots.py` (`K.activa`, `c21`), `docs/WORKFLOW.md` |
| Lámina (2026-12-24) | «cambia los bloques en la lamina 2b inicialmente a ser sonorous_deepslate mode horn, cuando se toque el cuerno pasa a mode note» | Los bloques de nota de madera del save se cambian por `sonorous_deepslate`: modo cuerno del cuadro 109 al 137 y, desde el 138, modo nota uno por uno, como `convertHornToNote` del mod (aquí mientras sopla). La lámina enseña los dos momentos | `blender/shots.py` (`sonoros`, `c21`, `c23`) |
| Lámina (2026-12-24) | «principalmente esparsas y de colores diferentes la particula predominante en el sift es sift_note […] las otras particulas deberian ser un poco mas reducidas»; «van mas que todo solo en pradera de sift y van un poquito alto» | `sift_note` en los siete pasteles del mod, solo en los planos de pradera y elevada; las demás bajan. Se ve en `lamina-final`, no en la sencilla | `blender/shots.py` (`SIFT`), `tools/blender/mc_look.py` |
| Lámina (2026-12-24) | «arregla en la lamina 6 como estan puestas las piernas» | Piernas abiertas hacia fuera para que no se crucen, Steve un poco más adelante para que el talón no entre en el bloque, y salto más alto al bajar | `blender/shots.py` (`agachado`, `c06`) |
| Lámina (2026-12-24) | «del fluido del sift sale la particula, ichor soul, ichor splash (varios) e icor_bubble» | El charco suelta almas, burbujas y gotas de los seis colores del fluido, con el ritmo de subida del mod; en 1, 3, 4, 5 y 6, sin pasar por delante de nadie. Se ve también en sencillo | `tools/blender/mc_look.py` (`ichor`), `blender/shots.py` |
| Lámina (2026-12-24) | «Apruebo la lámina, continua» | Lámina aprobada; la animación sigue en una sesión nueva | «Estado» y «Para animar» de este brief |
| Animación (2026-12-24) | Encargo de la sesión principal: la lámina aprobada convertida en video completo en borrador, mudo | 17 planos actuados, 73 s; sin aprobar todavía | `blender/shots.py`, `exports/borrador-animacion-v1.mp4` |
| Animación (2026-12-24) | «hay z fighting en el grass de the sift» | No era de la versión de trabajo: cada planta trae dos caras en el mismo plano. Ahora solo se dibuja la que mira a la cámara, como en el juego; vale también para el render final | `tools/blender/mc_sift.py` (`material`), borrador v2 |
| Animación (2026-12-24) | «el plano del deep dark, steve esta flotando, se quitaron los noteblocks encima de sonorous_deepslate» | Steve de pie en el suelo de la consola, detrás del muro bajo; vuelven los ocho `note_block` del save, cada uno sobre su `sonorous_deepslate`, y Steve los golpea. La cámara sigue quieta, pero más alta y más atrás para que el muro no tape los bloques | `blender/shots.py` (`c21`, `sonoros`), borrador v2 |
| Animación (2026-12-24) | «hay que mejorar la coherencia»: huida y charco, rechazo en el refugio, amistad junto al mismo charco, llegada a la cueva a pie, Sniffer en una sola secuencia, y al final entra primero el jugador y el Blub lo sigue; «la escena de durmiendo todo está perfecto» | Planos 5 a 16 rehechos y tres nuevos (19, 20 y 22); 13, 14 y 15 son una sola toma; 73 → 94 s; el 18 no cambia | `blender/*.py`, `script.md`, `boards/storyboard.md`, `edit/guion.txt` |
| Lámina (2026-12-24) | «busca maneras de hacer que a través de las láminas se comprendan todas estas cosas» | Una franja por toma con principio, claves y final, mapa del recorrido, qué quiere cada uno y enlace con la toma anterior; los saltos sin explicar salen en rojo | `tools/mc_lamina.py`, `tools/blender/mc_planta.py`, `docs/WORKFLOW.md`, skill `storyboard` |
| Render (2026-12-24) | «al hacer todas las correcciones pon a correr en google colab el renderizado, pruebas con L4 y si no te vas con T4, o el que salga menos costoso» | Autoriza Colab sin esperar la aprobación del borrador ni de la lámina final | `blender/render_colab/` |
| Al terminar el render (2026-12-24) | «cuando tengas el render completo y bien iluminado y bonito de la animacion apagas mi pc, esperas a cualquier otro agente a terminar» | Cancelado el 2026-12-25: «volvi ya no tienes por que apagar el equipo». No había nada programado; el render y su revisión siguen igual | `blender/render_colab/` |
| Animación (2026-12-24) | «hay que hacer mas polishing de las animaciones dsteve, puedes basarte en las minecraft references […] para mejorar la fluidez en animacion y poses de keyframes de steve. y un poquito nada mas en el bulb» | Steve con solape, asentado, pasos y respiración en todas las tomas; poses de `references/`: cabeza ladeada, piernas en A, brazos en V, torso que se dobla y se ladea. El Blub solo se ajusta a Steve; el 18 no cambia | `tools/blender/mc_vivo.py`, `blender/*.py`, borrador v6 |
| Animación (2026-12-24) | «para la escena del ancient city usa esta sheet que tome in game para arreglar la animacion del mob ese» | El Singer sale, canta y se va como en las capturas: `appear`, `sing` y `disappear` del mod, tamaño 1,2, chispas al salir y al irse, y aros del canto que llegan a cada bloque antes de su rayo. Sustituye al `appear` acelerado a 4 s | `blender/inicio.py` (`c21`), `tools/blender/mc_mobs.py`, borrador v6 |
| Animación (2026-12-24) | «que animaciones faltarian por polish, identifica y ejecuta» | Medidos pies, pausas y saltos de cada personaje. Rehechos: Steve niega con la mano (1), camina de puntas (3), pisotón (10), paseo alegre (20), carga con la pala y retroceso con pasos (13); al parar junta un pie y luego el otro. Del Blub, el giro al caer al charco (6) y su aparición, ya oculta tras Steve (19) | `blender/*.py`, `tools/blender/mc_vivo.py`, borrador v6 |
| Animación (2026-12-24) | «hay que darle mas tiempo a la escena del deep dark, expandirla y hacerla mas polished, se siente un rusheada ahora mismo» | De 7,8 a 14 s: Steve nervioso antes de soplar, el Singer sale casi a la velocidad del mod y de cerca, cada rayo nace con su golpe en el orden de la melodía, y Steve duda ante el portal antes de entrar. El video pasa de 94 a 103 s | `blender/inicio.py` (`c21`, `c23`), `blender/comun.py`, borrador v7 |
| Animación (2026-12-24) | «en la escena en la que steve esta durmiendo en el sift no es una cama si no una lana tirada, arreglalo por una cama» | Cama del juego, con patas y almohada, en 8, 9 y 19; amarilla, porque la roja se perdía sobre el suelo rojo. El cenital del 9 se inclina 30° para que se vea la altura | `blender/refugio.py`, borrador v7 |
| Animación (2026-12-24) | «deberia ser que como que aparece inesperadamente, entonces steve deberia caminar mas lento a camara y cuando se da cuenta del bulb es como que se arrastra por una fuerza a la pared, lo cual no deberia ser» | Paseo lento hacia cámara, medio dormido; al avanzar queda a la vista el Blub, que ya estaba detrás. Giro lento de cabeza, respingo en su sitio y un paso corto, sin arrastre | `blender/refugio.py` (`c19`), `tools/blender/mc_pasos.py`, borrador v7 |
| Animación (2026-12-24) | «en la escena en el corrupted sift esta traspasando bloques la pierna» | Steve y el Blub entran en curva por la repisa libre (12). Medidos los cruces con bloques en todas las tomas menos la 18 y corregidos los que se veían en 6, 13, 16, 21 y 22 | `blender/cueva.py`, `charco.py`, `final.py`, `amistad.py`, `inicio.py`, borrador v7 |
| Animación (2026-12-24) | Captura marcada: «arregla z fighting en la pata de atras cuando estan encerrados en el sift […] hablo de pata de la cama» | A la cama le faltaban caras, y la pata compartía plano con la pared. Ahora es el modelo completo del juego, separado 5 milésimas de las paredes | `tools/blender/mc_world.py` (`bloques`), `blender/refugio.py` (`cama`), borrador v8 |
| Animación (2026-12-24) | «en el 1:01 hay un corte extraño en esto que deberia ser una sola secuencia» | 10 y 11 son una sola toma (10). La 12 y la 13 tenían el mismo defecto y también se unieron (13). No cambian los tiempos | `blender/amistad.py` (`c10`), `blender/cueva.py` (`c13`), borrador v8 |
| Animación (2026-12-24) | «al final cuando el bulb entra en el portal dale tiempo a que caigan las particulas» | Un segundo más: caen al suelo y queda el portal solo 1/3 de segundo | `blender/final.py` (`c16`), borrador v8 |
| Animación (2026-12-24) | «cuando steve esta en el piso dale unos instantes mas quietos para hacerlo sentir un poco mas de silencio e incomodo»; «2/3 de segundo mejor» | 20 cuadros quieto antes de la primera vuelta; el resto del 18 no cambia. El video pasa de 103 a 104,5 s | `blender/final.py` (`c18`), borrador v8 |
| Animación (2026-12-24) | «mejora la animacion con un subagente la escena en la que el bulb salva a steve, ahora mismo se siente un poco muy floaty» | El tirón le arranca la pierna de apoyo, cae sentado acelerando en 9 cuadros, golpe seco sin rebote y polvo en el contacto; los pies apoyados no resbalan | `blender/amistad.py` (`c10`, 1766-1842), borrador v8 |
| Animación (2026-12-24) | «al terminar anota todas las correcciones y como hacer que no tengan que ocurrir a futuro, hazlo intensivamente» | Cada corrección de v6 a v8 tiene su regla y, si se puede medir, su aviso automático | `docs/WORKFLOW.md` («Errores que ya pasaron»), `_shared/tools/check_scene.py`, `tools/mc_shots.py` |
| Animación (2026-12-24) | «apruebo el borrador, sigamos con los sonidos» | Borrador v8 aprobado; se abre el bloque de sonido | «Estado» de este brief |
| Voz (2026-12-24) | Encargo del bloque de sonido: voz al guion vigente, cada frase en su acción del v8, sin tocar animación ni texto | 43 frases en clips sueltos; 30 son tomas del 23 y 13 son nuevas: 8 por texto nuevo y 5 porque la toma vieja no cabía o se comía una palabra. Siguen 20 cuadros sin voz al empezar la 18. «La regla estaba perfecta» cae al empezar la toma del portal, porque el eructo termina a 1 s del corte. Pendiente de aprobar | `edit/voz.py`, `edit/ep04-sift.fcproj` |
| Voz (2026-12-24) | «cambia "the sift" por el sift, tambien sube la velocidad de la voz a 1.25, tambien ajusta el script a ser mas conforme al video pues hubieron varios cambios de pacing» | «Primera regla del Sift»; toda la voz a 1,25x y de una misma lectura, salvo «Azul, redondo, ojitos». Frases nuevas donde la animación creció: «se puso a cantar», «Casi lo toco», «Ahí ya no me iba a seguir», «Y sin él», «Lo aventé. Se volvió a subir», «Ahora sí, a dormir», «Íbamos merendando» y «Que era por su bien». Sale «Frijol eructó»: ya se ve, y el remate queda justo después del eructo. Lo sustituye la fila siguiente de voz | `edit/voz.py`, `edit/guion.txt`, `script.md` |
| Flujo (2026-12-24) | «anota eso para que la proxima los sonidos sean primero, la voz lo ultimo de la seccion de sonido» | Orden nuevo del bloque: sonidos del juego, sonidos externos y música, voz. `montaje.py` ya acepta la voz al final | `_shared/WORKFLOW.md`, `docs/WORKFLOW.md` |
| Voz (2026-12-24) | «quedan muchos espacios muertos de voz, no deberia ser asi» | Guion ampliado donde la acción iba sola: de 51 a 71 frases y de 51,5 a 75,5 s de voz. La pausa más larga baja de 4,7 a 1,2 s; las de alrededor de 1 s caen en un sonido o en un gag. Aprobado: «Apruebo, sigue» | `edit/guion.txt`, `edit/voz.py`, `script.md` |
| Voz (2026-12-24) | «quita el pitch up, dejalo normal, que el 1.25 suba el pitch por si solo» | Fuera los +2 semitonos; 1,25x cambiando la velocidad de reproducción | `edit/voz.py` (`acaba`) |
| Sonidos (2026-12-24) | «Apruebo, sigue» | Voz aprobada. Capa de Minecraft y del mod: 325 clips sueltos de 62 eventos, lo que hace el mod suena con el evento de su `sounds.json` y sus clases; rugido, crecer, trago, eructo y ronquido no existen en el mod y se eligieron del juego; las ocho notas van en el orden de la melodía del mod. Aprobada el 2026-12-25 | `edit/sfx_minecraft.py`, `edit/sfx-minecraft.json` |
| Sonidos (2026-12-25) | «anida los sonidos de minecraft» | Los 325 clips están en la secuencia anidada «SFX Minecraft», en una sola pista; suena igual que antes. Copia previa en `_backups/ep04-sift_antes-de-anidar.fcproj` | `edit/ep04-sift.fcproj` |
| Voz (2026-12-25) | Corte del usuario en FilmCraft: «Y ya estaba adentro OTRA VEZ» empieza 14 cuadros antes, en el 1646 | Se respeta; manda el timeline, no `voz.json` | `edit/ep04-sift.fcproj` |
| Sonidos (2026-12-25) | «Apruebo, sigue» | Capa externa: 62 clips sueltos, uso libre. Silencio sin fondo en «Qué silencio» y del trago al eructo solo gotas. Sin música. Aprobada el 2026-12-25 | `edit/sfx_externos.py`, `edit/sfx-externos.json` |
| Render (2026-12-25) | «Añade almas y burbujas» (en 3, 4, 5, 6 y 10) | Era el efecto pedido en la lámina: `K.ichor` buscaba la superficie por el final del nombre y desde el segundo uso de la pradera no la encontraba. Arreglada la búsqueda; `check_scene.py` avisa si se ve ichor y no suelta nada. Los demás planos no cambian (huellas de todos sus cuadros). Los cuadros finales viejos de los cinco están en `blender/render_colab_v8/`. Aprobado con el clip: «Apruebo como están las partículas del clip, si añádelo donde sea pertinente»; se añaden el 8 y el 20, los otros dos planos donde se ve el charco | `tools/blender/mc_look.py` (`ichor`), `blender/comun.py`, `_shared/tools/check_scene.py` (`ichor_mudo`) |
| Render (2026-12-25) | «Si Lo que sea más optimo aplícalo» (sombra opaca del ichor, propuesta por la sesión de optimización) | La sombra del ichor es opaca y los copos no dan ninguna; la pradera tarda entre 5 y 8 veces menos en la PC. Solo cambia un poco la pared del charco bajo el agua, en 6 y 10. Los cuadros ya hechos de 1, 13 y 22 siguen valiendo | `blender/comun.py` (`Lugar.pon`) |
| Render (2026-12-25) | «cuando tengas el render completo y bien iluminado y bonito» | En la revisión a mitad del render, el Blub salía casi negro tras la ventana (1221-1272 y 1505-1523). Una luz que lo sigue lo deja azul y con cara; la animación no cambia. Esos 71 cuadros se repitieron en la PC, que da la misma imagen que Colab. Render completo: 3135 cuadros de 1080x1920 en una T4 (la L4 no estaba disponible), sin faltantes ni saltos; quedan 577,55 unidades. Pendiente de que el usuario lo apruebe | `blender/render_colab/`, `blender/refugio.py` (`asoma`) |
| Render (2026-12-25) | «Dejarlo así» (salto de luz al cruzar el portal, 0:17) | En el render final Steve tapa la luz del portal y en el cuadro 524 se enciende de golpe; en el borrador subía poco a poco. Se queda como destello del cruce. Era lo único que marcó la comparación de los 3135 cuadros (522 y 523) | `blender/render_colab/`, `qa/cruce-portal.mp4` |
| Montaje (2026-12-25) | «hazlo con eso abierto» | Render final en el timeline con el mismo nombre y 159 subtítulos con los tiempos de la voz del timeline. Sin subtítulos en los primeros 108 cuadros, donde está el rótulo; siete momentos con otra altura para no tapar caras; «La cama es suya», en amarillo hasta el corte. Voz, sonidos y rótulo no cambian. Aprobados los dos el 2026-12-25: «si apruebo» | `edit/ep04-sift.fcproj`, `edit/subtitulos.txt`; copia previa en `edit/_backups/ep04-sift_antes-del-montaje.fcproj` y borrador en `exports/ep04-sift-limpio.borrador-v8.mp4` |
| Música (2026-12-25) | Propuso «Numbers», de TEMPOREX; tras ver que un reclamo bloquea los Shorts de más de un minuto: «Exportar sin canción» | Video sin música. Si se quiere, se añade al subirlo desde la biblioteca de la app; tramo propuesto 0:56-1:13. No está comprobado que la canción esté en la de Shorts | Publicación |
| Montaje (2026-12-25) | Cortes del usuario en FilmCraft, sin guardar al pedir el export | Fuera «Que alguien tenía que cuidar el pasto» y sus subtítulos; las tres frases siguientes, unos 24 cuadros antes. Se guardó su versión y se exportó así: -14 LUFS, -2,1 dBTP, QA PASS. «Ese fue / mi error» entra 8 cuadros después de la voz (1:39,6); el usuario lo deja: «Déjalo así» | `edit/ep04-sift.fcproj`; versión anterior en `edit/_backups/ep04-sift_antes-de-exportar.fcproj` |
