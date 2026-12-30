# Flujo de producción de Minecraft

Las etapas, las aprobaciones y las reglas generales están en [`_shared/WORKFLOW.md`](../../_shared/WORKFLOW.md): **léelo primero**. Aquí va solo lo propio de Minecraft. El modelo es `episodes/test-1.0-mc`: ante una duda de formato, mira cómo quedó ahí.

## Etapas en Minecraft

| Etapa común | En esta suite |
| :-- | :-- |
| 2b. Boceto animado | `mc_shots.py boceto` → `exports/boceto-vN.mp4`, con la voz guía y el plano y el segundo escritos en cada cuadro. Poses de la librería y recorridos en línea recta |
| 3. Lámina | En Blender con visuales sencillos, o con imagen generada, según elija el usuario |
| 4. Borrador | `exports/borrador-animacion-vN.mp4`, con los mismos visuales sencillos. Aquí se cierran planos, gags y animación |
| 4b. Lámina final | Al aprobarse el borrador, el agente **propone** ver `boards/lamina-final.jpg`: los mismos cuadros con el look y la calidad finales. **Espera aprobación.** Al enseñarla se avisa de que el sí lanza el render en Colab y gasta unidades |
| 5. Borrador en el timeline | `mc_shots.py edicion` y `montaje.py`. Los rótulos de `edit/rotulos.json` entran en su propia pista |
| 6. Sonidos propios | Sonidos del juego con `tools/mc-assets.ps1`: `edit/sfx-minecraft.json` y un WAV por sonido en `edit/clips/` |
| 7. Sonidos externos | `_shared/assets/sfx`, uso libre: `edit/sfx-externos.json` y sus clips |
| 8. Montaje | `edit/<ep>.fcproj` en FilmCraft, creado en la etapa 5 con el borrador; la voz entra la última, en la 7b |
| 9. Render final | Corre en Colab desde que se aprueba la lámina final (`mc_shots.py colab`), a la vez que las etapas 5 a 8. Al terminar la edición, `mc_shots.py limpio` lo pone en lugar del borrador |

## Sencillo mientras se crea, máximo al aprobar

Decisión del usuario (2026-12-24). El mismo `shots.py` da las dos calidades; no hay que cambiar nada en él.

1. **Crear en sencillo.** Primero `boceto`, para la historia y el ritmo: en una copia de `ep04-sift` (104 s de video) tardó 2 minutos y medio, escena incluida. `lamina` y `borrador` van también sin sombras, sin niebla con luz, sin motas y sin desenfoque. Se ven bien las poses, las caras, los gestos, el encuadre y el ritmo. En una copia de `ep04-sift`, la lámina de 22 cuadros tardó 43 s y el borrador va a unos 0,3 s por cuadro (antes, hasta 7,7 s). Ahí se cambia todo lo que haga falta: ideas, gags, planos y animación. La luz y las sombras no se juzgan en esta fase.
2. **Aprobado el borrador, proponer la lámina final.** `lamina-final` tardó unos 8 minutos y medio en esa misma copia (22 cuadros, escena incluida) antes de las [sombras fijas](COLAB.md#sombras-fijas); ahora 3 cuadros tardan 18 s en vez de 76. Se lanza en segundo plano. Aquí se juzga lo visual. Un cambio de look se hace en `LOOK` o en los ajustes del plano, y solo se repite ese plano; el borrador sigue valiendo.
3. **Aprobada la lámina final, dos cosas a la vez:**
   - `colab` en segundo plano, con el episodio en calidad máxima. Lo lanza y lo vigila una sesión nueva y corta, `<ep> · 3 Render`: cada consulta en la sesión de animación relee todo su contexto (en `ep05-pechera`, 20 M de tokens). La luz se aprueba antes, en la lámina final, mirando varios cuadros de cada plano oscuro o interior.
   - `edicion` y el montaje sobre el borrador, en la sesión de sonido: primero los sonidos y al final la voz.
4. **Cerrada la edición y terminado Colab,** guardar y cerrar FilmCraft y hacer `limpio`. Mismo nombre y mismos cuadros: cortes, sonidos y subtítulos no se mueven.

Si el usuario corta en el timeline, Colab no se entera ni hace falta. Si pide cambiar la animación con Colab en marcha, se detiene, se rehace `borrador` y se vuelve a lanzar `colab`: conserva los planos que no cambiaron.

## Un comando por etapa

Todo parte de `episodes/<ep>/blender/shots.py`. Antes de escribirlo, busca en [PIEZAS.md](PIEZAS.md). Cada comando construye la escena, le pasa `check_scene.py` y muestra solo lo que hace falta leer:

```powershell
python tools\mc_shots.py episodes\ep01-slug boceto
```

```powershell
python tools\mc_shots.py episodes\ep01-slug lamina
```

```powershell
python tools\mc_shots.py episodes\ep01-slug borrador
```

```powershell
python tools\mc_shots.py episodes\ep01-slug lamina-final
```

```powershell
python tools\mc_shots.py episodes\ep01-slug colab
```

```powershell
python tools\mc_shots.py episodes\ep01-slug edicion
```

```powershell
python tools\mc_shots.py episodes\ep01-slug limpio
```

- `boceto` dibuja uno de cada 5 cuadros y lo deja quieto hasta el siguiente. Los cortes y la duración son los reales. No revisa pies, roces ni partículas: eso toca en `lamina` y `borrador`. El mismo `shots.py` sigue después con la animación.
- `lamina` dibuja una franja por toma (`boards/lamina-1.jpg`, `-2`…): cómo empieza, las claves y cómo termina; un mapa visto desde arriba con el recorrido de cada personaje, el charco o el portal y la cámara; y, entre franjas, qué enlaza una toma con la siguiente. Los textos van en `boards/lamina.json` (formato en `tools/mc_lamina.py`); recorridos, tiempos y saltos salen de la escena. Si alguien aparece lejos de donde estaba, cambia de sentido en pantalla o cambia el escenario y `enlace` no lo cuenta, sale en rojo y como AVISO: se corrige la historia o se escribe el enlace antes de enseñarla. La forma antigua (`[[número, cuadro, "voz", "acción"], …]`) sigue valiendo.
- `borrador` pone la voz según `edit/montaje.json`, numera las versiones y deja en `qa/tira.jpg` los planos nuevos para revisarlos de un vistazo. Mira esa imagen y después solo los cuadros dudosos. Además revisa las tomas que cambiaron y escribe los AVISO de «Antes de enseñar un borrador».
- **Disciplina de imágenes y contexto (auditoría 2026-12-29):** no leas `.png` completos (`preview_*.png`, `hoja.png`) para revisiones generales; usa JPEG (`q=82`, lado largo ≤ `1280 px`, objetivo ≤ `200 KB`) y reserva `.png` solo para recortes puntuales (`crop` ≤ `800 px`) de defectos finos. Si una revisión supera `6–8` imágenes o requiere ver movimiento del MP4, pásala a Antigravity (Gemini). Al llegar a `180–200k` tokens o tras `1` compactación, cierra anotando en `brief.md` y abre una subsesión nueva. Detalle completo y tabla de modelos (Sonnet para ejecución, Opus para Historia/Storyboard/bloqueos): [`_shared/workflow/ahorro-contexto.md`](../../_shared/workflow/ahorro-contexto.md).
- `lamina-final` construye aparte la escena con todo el look, en `blender/render_final/`, y usa los mismos textos de `lamina`.
- `colab` renderiza esa escena con L4 en `blender/render_colab/` y retoma donde se quedó. Primero, unos 24 cuadros del plano más exigente (`colab -Start 617 -End 640`): cuentan para el final y dicen cuánto tardará el resto. No se lanza Colab a mano con el `.blend` sencillo: saldría sin look.
- `edicion` pone el borrador aprobado, sin voz ni rótulos, en `exports/<ep>-limpio.mp4`. Se ve menos nítido que el final. Si cambia la animación, se repite después de `borrador`.
- `limpio` compara los cuadros de Colab con el borrador aprobado y pone el render final con ese mismo nombre, así que el timeline no se toca. Si algo no coincide, se detiene y dice qué cuadros mirar; si están bien, se repite con `--visto`.
- `construir` sirve para probar una escena sin renderizar. Un plano se revisa en 3 o 4 cuadros (antes, durante y después del gesto), no solo en el de la lámina.
- Una pieza nueva va en su propio archivo de `tools/blender/`. Tocar `mc_lib.py` o `mc_episode.py` cambia la huella de todos los planos de todos los episodios y obliga a repetirlos.
- Varios Blender a la vez chocan en el PNG temporal: cada uno con su propia carpeta `TEMP`. Con un juego abierto el render tarda el doble o más; baja a uno solo.
- Sin voz: quitar `voz`, `palabras` y `frases` de `edit/montaje.json`.
- Solo se repiten los cuadros que cambiaron, y los que solo cambiaron de sitio se copian. Si no cambió ningún archivo, la escena tampoco se vuelve a construir. Lo guardado para esto está en `.cache/` y se puede borrar; `--todo` lo ignora. Para cambiar un plano, busca su número en `shots.py` (`# 14`); no hace falta leer el archivo entero.
- Lo sencillo es para decidir. El render final sale completo de Colab, a 1080x1920 y con la calidad de siempre.

## Antes de enseñar un borrador

Petición del usuario (2026-12-24): lo que ya corrigió una vez no debe volver a salir. `lamina` y `borrador` revisan solos las tomas que cambiaron. **Cada AVISO se corrige, o se mira el cuadro y se marca el motivo en la escena** (`camara["corta_ok"] = "…"`; la lista está al principio de `check_scene.py`). No se entrega un borrador con avisos sin mirar.

| AVISO | Qué se vería | Arreglo |
| :-- | :-- | :-- |
| «están en el mismo plano y parpadean» | *Z-fighting* | Separar la pieza 0,005 bloques de la pared o del suelo |
| «le falta una cara y se ve por dentro» | Un hueco, o la pared a través de una pata | Hacer la utilería con `mc_world.bloques`. No se copia la malla de otro escenario: allí faltan las caras que tapaba el bloque de al lado |
| «pon una ventana real, no half blocks estirados» | Al abrir un hueco en una casa importada quedan losas y escaleras cortadas, o un marco de tablas delgadas | Quitar enteros los adornos que toca el hueco y rehacer el marco con bloques completos y vidrio (`VENTANAL` y `_vidrio` de `ep05-pechera/blender/comun.py`). Mirarla por dentro y por fuera |
| «se ve muy poco él» | Con el look final, Steve queda como silueta cuando se aleja del punto del cuadro clave o un árbol tapa el sol | Mirar varios cuadros por plano en `lamina-final`, no solo el clave. Subir el sol (`sol_el`) y añadir una luz de frente `solo=True, brillo=0` (con reflejo, la armadura sale blanca); con `en=(x, y, z)` va donde está él (`AJUSTES` de `ep05-pechera`) |
| «steve se ve iluminado él pero lo demás casi no, lo cual es raro» | Se aclara al personaje con luces `solo=True` y el lugar queda negro: parece recortado | En sitios oscuros, subir primero el `ambiente` del plano para que se lean paredes y suelo, y después una luz suave al personaje. El misterio lo dan el color y las zonas en penumbra, no el negro |
| «metido en un bloque» | La pierna o el cuerpo atraviesan el terreno | Cambiar el recorrido (una curva, medio bloque más allá), no solo la pose |
| «resbala con los dos pies» | Patina, flota o lo arrastra una fuerza | `clava` para los pasos. Si se va por el aire, `bota` |
| «piezas aparecen… y el corte es en el…» | Partículas cortadas en el aire | Alargar la toma hasta que caigan y dejar unos 10 cuadros más |
| «partículas que desaparecen a la vez en el aire» | Una nube o una salpicadura se borra de golpe | Que cada una dure distinto y pase por sus sprites hasta el más pequeño (`apaga` y `humo` de `ep05-pechera/blender/comun.py`), o que siga hasta caer (`gotas`) |
| «gira… grados seguidos» | Da casi una vuelta entera para mirar a un sitio que tenía al lado | Escribir el ángulo de llegada por el lado corto (178° → 280°, no → −80°). Si la vuelta es el gesto, `raíz["gira_ok"] = "motivo"` |
| «arranque en falso» | Parece que sobró el principio de la toma | Empezar ya en movimiento, o esperar 20 cuadros o más si el silencio cuenta algo |
| «casi el mismo encuadre» | Un salto extraño en medio de una secuencia | Una sola toma con un solo `actua`: al empezar otra, los muelles se reinician y la pose salta |
| «la imagen salta» | Un gesto o una luz de un cuadro para otro | Mirar los dos cuadros. Un golpe o una luz que entra están bien; una cabeza que se ladea de golpe, no |
| «deja pasar la luz y da sombra» | Nada: el cuadro tarda varias veces más | En un líquido, `use_transparent_shadow = False` en el material: la sombra queda opaca y casi igual. En copos, motas y destellos, `visible_shadow = False`. Si hace falta la translúcida (vidrio), `objeto["sombra_ok"] = "motivo"` |

Si aparece un defecto, se busca el mismo en todas las tomas antes de entregar: al unir la 10 y la 11 de `ep04-sift` salió que la 12 y la 13 tenían el mismo corte.

Lo que no se puede medir se mira toma por toma, sin sonido:

1. **¿Pesa?** Todo movimiento brusco tiene causa, dirección y un instante de contacto. Quien cae acelera (medio bloque en 7 a 11 cuadros, cada uno más que el anterior), da un golpe seco sin rebote y suelta polvo en ese cuadro; cabeza y brazos llegan tarde. Quien tira también se apoya y se frena. Una pierna en el aire no espera quieta.
2. **¿La sorpresa sorprende?** Lo que aparece ya estaba ahí, tapado, y queda a la vista por el movimiento normal del personaje. Lo ve primero el público y después él. El personaje va lento antes y reacciona en su sitio; no sale despedido.
3. **¿Tiene tiempo?** El momento más grande del episodio no va apretado. Se cuentan sus acciones y cada una tiene preparación, acción y reacción; si no caben, se alarga la toma antes de acelerar una animación.
4. **¿El objeto es el del juego?** Una cama es la cama, con patas y almohada, no una lana. Y su color se distingue del suelo y de la pared donde está.

## Mundos y mods reales

El terreno y los mobs salen del juego, no se arman a mano. Modelo: `episodes/ep04-sift/blender/shots.py`.

1. **Terreno.** Se copia el save y se trabaja en la copia, nunca en el original. Se recorta la zona a un archivo pequeño y `shots.py` la carga; lee también bloques de mods:

   ```powershell
   python tools\blender\mc_world.py extraer <copia del save>\region x0 x1 y0 y1 z0 z1 episodes\<ep>\blender\terreno\pradera.npz
   ```

2. **Colocar.** `Lugar.pon(plano, (x, y, z), giro)` deja ese bloque del juego en el origen del plano; `aqui` pasa coordenadas del juego al plano y `alto` da la altura del suelo. `claro` quita plantas donde estorben al personaje o a la cámara. Antes de elegir un sitio se comprueba que sea plano y que no haya una pared entre cámara y sujeto.
3. **Texturas.** El orden de búsqueda está en `PACKS` de `mc_world.py`: el primer pack que tenga el archivo gana. Si el mod tiene versión Bare Bones, va antes que las texturas del mod.
4. **Antes de inventar, el mod.** Datos y animaciones: `assets/<mod>/` dentro del `.jar`. Lo que no esté ahí está en las clases, y se lee con `javap -p -c -constants`. Si `javap` rechaza la versión, se cambia el byte 7 en una copia de la clase. Se extraen solo las clases que hagan falta: el `.jar` entero tarda minutos.
5. **Qué buscar.** Líquido: cuadros, ticks por cuadro, bloques por repetición, transparencia y partículas. Aparición: punto exacto, dirección, animación y duración. Cielo: colores por momento del día.
6. **Animación del mod.** `clip` la lee del JSON y `superpone` la pone encima del recorrido (en `ep05`, `mezcla` hacía que los gestos con claves sueltas duraran un cuadro y los mobs pararan en seco; quien corre frena y arranca con `ruta(…, arranca=, frena=)`). Si no cabe en el plano se acelera y se le dice al usuario cuánto.
7. Si algo no sale bien (conversor, modelo, armadura), se dice qué se probó antes de poner un sustituto.

## Correcciones con imagen

- **Recuadro sobre una captura:** es el encuadre exacto. Misma cámara; lente × (alto de la captura ÷ alto del recuadro), y el desvío del centro va en `shift_x` y `shift_y`.
- **Garabato sobre un objeto:** quitarlo o cambiarlo ahí, solo lo marcado.
- **Imagen de una pose:** se copia pieza por pieza (qué tapa a qué, dónde arranca cada extremidad, hacia dónde va el pie), y se compara de cerca con la referencia antes de entregar. «Parecido» no basta con acertar la idea general.
- Una captura de prueba que el usuario eligió vuelve con el mismo encuadre: se guardan posición, objetivo y lente de cada una.
- Cada petición queda en la tabla del `brief.md`. Si cambia lo que se cuenta, también en `storyboard.md` y `script.md`, y se rehace la lámina completa para que apruebe lo que hay.

## Reglas

**Animación**
- Un mob de un mod se arma y se anima con el modelo y las animaciones del propio `.jar` (JSON de GeckoLib o clases). El tamaño también: la escala está en su `*Renderer` (`withScale`) y se compara con el alto registrado (`sized`); va en `ESCALA` de `mc_mobs.py`. Lo mismo vale para líquidos, cielos, partículas y apariciones: ver «Mundos y mods reales».
- Un dolly zoom dura hasta el corte, y lo que se acerca a cámara va en `C1`.
- Toda acción física se entiende paso a paso: subir a un bote es golpe, caída y asiento, sin giros raros.
- Un silencio incómodo se actúa: al menos 20 cuadros quieto (2/3 de segundo) antes del primer gesto. Entre 5 y 15 parece un descuido de montaje.
- Un golpe llega: atacante, bloque y objetivo en el mismo eje, el puño toca y quien lo recibe se tiñe de rojo como en el juego.
- Entre planos seguidos, la distancia entre personajes se mantiene: quien persigue avanza siempre al mismo ritmo.
- Un mob pesado que camina o corre hace temblar un poco la cámara en cada pisada (`mc_moves.tiembla`). Si se enfada, lo hace con todo el cuerpo y con la cara a la vista.
- Si hay que contar bloques apilados, la separación entre ellos se ve: con Bare Bones la tierra al ras parece una sola pieza.
- Un personaje no cambia de sitio entre planos seguidos sin que se le vea moverse, y la cámara no cruza el eje.
- Un bloque que pasa de la mano al suelo es el mismo objeto, a tamaño real; no aparece de golpe.
- Una pose se logra moviendo piezas enteras, sin doblar rodillas ni codos: la extremidad gira y, si hace falta, su arranque se desplaza y asoma por delante del pecho, como en los tráilers. Agachado, sentado y manos en las rodillas están en [PIEZAS.md](PIEZAS.md).
- La pierna no se separa de la cadera para llegar más lejos: baja la cadera, se abre la zancada y el torso compensa. Se mira desde un lado (`pie` en `c03` de `ep05-pechera/blender/bosque.py`).
- Que se vea dónde pisa. Un personaje de rodillas con las piernas escondidas detrás parece metido en el piso; en un plano picado, un pie va por delante.
- Los pies van a la altura real del bloque que pisan (`Escena.alto`), también en cada paso si el suelo tiene escalones.
- Quien duerme, espera o descansa también se mueve: se voltea, respira, parpadea. Una pose fija al final del video se siente congelada.
- Nadie atraviesa paredes ni puertas, y un personaje que pasa junto a una puerta abierta deja aire a la vista entre los dos. `check_scene.py` da AVISO.
- Una acción seguida va en una sola toma: huir y sacar un bloque, tocar el cuerno y las notas, cruzar el charco y ver llegar al que persigue. Si dos cuadros de la lámina comparten lugar, la cámara se queda y se acerca o se abre; no hay corte.
- Nada del fondo (faroles, postes) queda pegado a la cara o al objeto del que trata el plano.
- Farol de aldea: dos vallas y un bloque de lámpara (`mc_sets.farol`).
- Al romper un bloque, el bloque **no se encoge**: lleva encima las grietas `destroy_stage` y suelta partículas planas.
- **Explosiones 2.5D con bordes pixelados:** cuando haya una explosión, usar capa 2.5D estilizada (sin humo realista) que **deforme y pixele los bordes de los modelos situados enfrente** de la explosión (receta en `references/skitlessq-style.md` §3 y `docs/PIEZAS.md`), acompañada de *impact flash* breve (2–3 cuadros).
- **Cadencia Spider-Verse más fluida a 30 fps:** usar `30 fps` por defecto (`C2` = 15 poses/s en poses/actuación y `C1` = 30 poses/s en acción rápida, combates, desplazamientos y acercamientos). Evitar `C3`/`C4` prolongados; mantener el toque *choppy* curado sin que se sienta trabado (ver `references/cadencia-variable.md`).
- En Shorts *faceless* 3D, el pacing carga toda la retención: arranque con movimiento y sin silencio muerto en `0,0 s`, y cierre en seco apenas cae el remate (sin dejar 1–2 s extra de silencio).
- Al fijar un estilo nuevo en `references/`, revisar al menos **3 videos** del canal referente (nunca 1 solo).
- El resto de reglas de Blender está en el skill `mc-blender-cinematic`.

**Look** ([guía](../references/minecraft-official-trailers-style.md))
- Cada plano declara su situación en `K.activa` (`dia`, `pradera`, `atardecer`, `bosque`, `interior`, `cueva`, `ritual`, `fantasia`), antes de `begin`. Lo que un plano necesite distinto va en su ajuste, no en la situación.
- En la lámina final se compara cada plano con el cuadro modelo de su situación, uno al lado del otro. Se mira que la cara esté en luz, que se separen primer término, personaje y fondo, y que la sombra tenga color.
- Todo lo que brilla en la historia emite: `K.emisor` para objetos y `fuentes` para faroles y velas del terreno.
- Nada que deje pasar la luz da sombra translúcida: los líquidos la dan opaca (sin ella, la pared del charco sale más clara bajo el agua) y los copos, motas y destellos no dan ninguna. Las copias de un escenario conservan ese ajuste. EEVEE rehace la sombra translúcida en cada muestra.
- Antes de mandar un episodio a Colab se mide un cuadro **de cada plano** a calidad final. Si uno tarda más del doble que los demás, se busca la causa antes de gastar unidades.
- **Brillo y tramos oscuros para TV + móvil** *(lección de `ep05-pechera`, 29-12-26)*: YouTube Shorts ve **31–40 % en TV**, donde una cueva oscura larga hunde la retención (`1:27 → 1:06` en `ep05`). Meta: **brillo medio (luma RGB) `≥ 80`**, **saturación `≥ 70`** y **máximo `20 s` oscuros continuos** — intercalar un plano luminoso o subir luz ambiental/color antes de aprobar la lámina final. `qa-export.ps1` mide `format=gray` (BT.601, ~12 pts menor que RGB: `ep04` `75.4` vs `ep05` `44.9`) y avisa con `minAvgLuma: 65`, `darkLumaThreshold: 60`, `maxDarkRunSec: 25` (`suite.json`).
- Partículas con texturas del juego o del mod y un solo tamaño de píxel. `K.burst` reemplaza al de `mc_particulas`.

**Encuadre y rótulo**
- **IMPORTANTE — Marca de agua `@cubic.tron` obligatoria antes de exportar** *(2026-12-26)*: incluirla en el timeline (opacidad discreta `~25–35 %`, zona segura interior donde no la tape la interfaz de Shorts/Reels/TikTok ni se recorte fácil en reposts). Si falta al llegar a etapa 8/10, avisar y añadirla antes de exportar.
- En cada cuadro se ve completo lo que cuenta la frase: la pose, el objeto y el texto, cada uno en su zona. Con rótulo en la zona media-baja, la acción va arriba y debajo queda una superficie lisa (agua, suelo, cielo).
- Lo que tape al sujeto se quita del decorado solo en ese plano (trampillas al pie de una cama, plantas, vigas). El `.blend` de origen no se toca: se borra en la copia cargada en memoria.
- Un cenital cerrado aísla; si el chiste depende del lugar, va un plano abierto que lo enseñe.
- Un objeto protagonista se reconoce por su color. AgX apaga amarillos y cianes: si sale pálido, se le da el color de la textura con `mc_sift.emite`.

**Render**
- Colab con L4. Si no hay máquina disponible (error 503), el script insiste solo cada 2 minutos durante una hora; después, preguntar una sola vez si se pasa a T4 (en `ep02-golem-3-bloques` la L4 falló tres veces seguidas y la T4 entró a la primera).

**Sonido**
- En cámara lenta baja el tono y no se enciman golpes.
- El primer golpe suena en la primera muestra. El último no deja cola ni silencio: el sonido llega vivo al corte y empalma con el cuadro 1.
- Nunca `entity.player.breath` (usuario, 2026-12-27). `tools/mc_sfx.py` lo rechaza; los sonidos vetados van en `VETADOS`.
- El remate hablado termina antes del golpe. Si coinciden, se adelanta la frase en `frases`.

**Rótulo de meme** (texto fijo en pantalla, modelo `episodes/ep03-memoria-puerta/edit/textos.py`)
- Líneas de 21 caracteres como mucho, en fuente pixel, con contorno negro grueso y sin caja.
- Del 75 al 82 % del ancho, unos 100 px libres a cada lado y en la zona media-baja, por encima de la interfaz de Shorts.
- Se comprueba en un cuadro reducido a 350 px de ancho: si no se lee en medio segundo, es pequeño.

**Subtítulos** (`assets/subtitulos.json`)
- Blanco con contorno oscuro en fuente pixel; el remate, solo, en amarillo y más grande.
- Arriba (unos 430 px). Se sube o baja en el plano que lo pida, sin pasar por encima de 250 px: ahí los tapa la interfaz de Shorts. Sin datos ni precisiones en pantalla.

**Retención, interacción y publicación** (aprendizajes de `test-1.0-mc`, 2026-12-22)
- **Premisa antes del segundo 5:** explicar o mostrar la regla central al arranque; en `test-1.0-mc` se terminó de decir en `0:10`, la curva cayó hasta `0:13` y de `0:14` a `0:39` se mantuvo plana.
- **Sin falso final** *(usuario, 2026-12-27, `ep05`)*: antes de un plano tranquilo tras un remate (dormir, volver a casa) tiene que haber un hilo abierto a la vista, o se va el espectador antes de la última parte.
- **Duración y ritmo según formato** *(2026-12-28; calibrado con `ep05-pechera` el 29-12-26)*: gag corto **28–34 s** (máx. ~40) o serie narrada **85–100 s** (evitar inflar a `120 s` alargando reacciones: bajó `comp.` en TT `28.1% → 25.2%`, `vistas/esp.` en IG `1.61× → 1.49×` y `AVD` en YT `74% → 54%`). En series: plano promedio **`≤ 6–7 s`** (`≥ 12` cortes fuertes/min, sin tramos >15 s sin corte) y **`≥ 38–40` frases de voz/min** (`ep04` hizo `74%` AVD con `13.1` cortes/min y `40.8` frases/min; `ep05` bajó a `54%` con `9.0` y `29.6`).
- **Apertura `0:00–0:09` limpia y sin regalar el payoff:** en `0:00–0:03`, **cero colisión** entre subtítulos, barra de corazones y rótulo principal (el rótulo debe comunicar la promesa sin depender de leer un subtítulo encima de un HUD), y plantear la **pregunta/tensión viva** sin resolver el *payoff* completo en el segundo `0:02`. En `0:04–0:09`, evitar caer en `5 s` oscuros mostrando la espalda del personaje: mantener luz/contraste o cortes cada `1–2 s` (en `ep05`, el descarte YT subió de `12.7%` a `17.9%`).
- **Loop y re-watch (Instagram `1.61× → ≥ 1.70×`):** cierre que empalme al cuadro `1` + al menos **1 detalle de `1 s` escondido/pausable** (guiño, mob o meme interno como `"redondo"`). Mientras IG no alcance **`500` seguidores** para Trial Reels (`147` al 29-12-26), probar **1 sola variable de `0–4 s`** por episodio y reciclar ganadores de guardados en versión más corta (`75–85 s`) a las 2–4 semanas.
- **Checklist obligatorio antes de publicar (YT + IG + TT)** *(29-12-26, `ep05` salió con `0/500` tags en YT y sin `#thesift`/`#blub`/mod en IG)*:
  1. **Título YT limpio sin CTA** (el CTA va hablado/en pantalla y en comentario fijado), con **`#minecraft`** + mod/tema (nunca `#animation`).
  2. **Tags YT `300–450/500` caracteres:** base de la serie (`ep04` + búsquedas reales) + tema del episodio.
  3. **Caption IG / TT:** gancho corto + **pregunta concreta de debate** (no solo una palabra como `FRIJOL`, que no movió comentarios) + dato/mod (*`Mod: Mielon's The Sift. El oficial llega en 2027.`*) + `3–5` hashtags con keyword (`#minecraft #thesift #blub #minecraftespañol`).
  4. **Descripción YT:** 1–2 frases gancho + crédito del mod + *«Animación hecha en Blender»* + hashtags.
  5. **Video relacionado bidireccional en YT:** enlazar el nuevo desde el anterior y viceversa.
  6. **CTA y perfil:** ligar el *follow* al ***cliffhanger*** (*«sígueme para ver qué quiere el Singer»*, ≤ 2 s, corte seco) y fijar arriba los 2 mejores Reels en IG para subir conversión a seguidor (`0.15% → 0.5%+`).
- **Cada capítulo se entiende solo:** quien no vio los anteriores entiende los primeros 20 s, con pocos nombres y conceptos nuevos, y el gancho ocurre dentro de la historia. En series, el mundo o bioma se ve antes del `0:08`.
- **Frame 0 en conflicto y cierre en seco:** abrir ya en la acción rara (no caminando normal) y cortar `0,2–0,3 s` después del remate para evitar el escalón de caída de los últimos 2 s (`0:39–0:41` en `test-1.0-mc`) y facilitar el bucle.
- **Título en español gamer, sin `#animation`:** `#animation` en inglés tiende a empujar el Short hacia Smart TV/tablet pasiva (`30 %` TV + `7 %` tablet en `test-1.0-mc`), donde casi no hay likes ni comentarios. Usar títulos directos al jugador de Minecraft y revisar el `%` de TV en el siguiente reporte.
- **Interacción:** un solo CTA por video según [la regla común](../../_shared/workflow/historia-y-storyboard.md), más remates físicos/reconocibles (likes y compartidos por reflejo) o un detalle escondido de 1 s en el fondo. Al publicar, **no pasar el enlace a amigos**; dejar y fijar de inmediato un comentario corto y humano (pasado por `/humanizer`, pregunta de 1–3 palabras: número, elección binaria o mob para parte 2) y responder rápido los primeros 5–10 comentarios.
- **Medición a 16–24 h:** pedir el reporte con números exactos a Ask Studio (vistas, interesadas, se quedaron vs. deslizaron, duración promedio, % reproducido, interacción %, fuentes, dispositivos y **AVD en TV vs. celular**), anotar el **título exacto usado** y si llevaba tags, y registrarlo en `episodes/retention-tracker.csv` y `docs/ESTADISTICAS.md`.

## Valores por defecto

| | |
| :-- | :-- |
| Formato | Short 1080x1920 a **30 fps**, gag corto **28–34 s** (máx. ~40) o serie narrada **85–100 s**, español latino, todo en Blender |
| Voz | La misma en todos los episodios; en `ep04-sift` el usuario la pidió más rápida y un poco más aguda. La animación no la espera: se anima con los tiempos del storyboard y la voz definitiva se ajusta en el montaje |
| Animación | **30 fps** con cadencia fluida: `C1` (30 poses/s) en acción/movimiento rápido y `C2` (15 poses/s) selectivo en poses y remates; cámara, partículas y objetos en vuelo en `C1`; sin *motion blur* |

## Comandos

Voz, tiempos por palabra, revisión de la escena y montaje: en el flujo común.

```powershell
Copy-Item -Recurse .\episodes\_template .\episodes\ep01-slug
```

```powershell
python tools\mc_shots.py episodes\ep01-slug colab -Start 617 -End 640
```

- `tools/mc_sfx.py`: capas de sonido del juego y externa, con recetas. Extrae solo los sonidos que falten. Ejemplo: `episodes/test-1.0-mc/edit/sfx_minecraft.py` y `sfx_externos.py`.

## Histórico de errores resueltos

El registro completo de incidencias de episodios anteriores (`test-1.0-mc`, `ep03`, `ep04-sift`) vive aparte en [POSTMORTEMS.md](POSTMORTEMS.md) para no inflar el contexto de cada sesión. Cuando el usuario corrija algo repetible, añade la regla aquí (o en `_shared/workflow/` si aplica a todos los canales), el caso en `POSTMORTEMS.md` y, si se puede comprobar, en la herramienta.
