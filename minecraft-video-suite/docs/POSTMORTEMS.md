# Postmortems — Errores que ya pasaron (Minecraft Video Suite)

Registro histórico de [docs/WORKFLOW.md](WORKFLOW.md). **No es lectura de rutina en producción**; se consulta al auditar regresiones o ampliar `check_scene.py`.

| Qué pasó | Qué lo evita ahora |
| :-- | :-- |
| Codos y rodillas doblados en la lámina (`test-1.0-mc`) | `mc_lib.Char` crea rigs rígidos y `check_scene.py` da FALLO |
| La mesa se encogía al romperse (dos veces) | `mc_lib.crack` y `chips`; `check_scene.py` da FALLO |
| Zoom a la gallina trabado | `check_scene.py` da FALLO si la cámara va a saltos |
| Dolly zoom que se detenía antes del corte | `mc_moves.dolly` llega hasta el corte; `check_scene.py` da AVISO |
| Los mismos scripts de borrador, lámina y revisión se reescribían en cada vuelta | `tools/mc_shots.py` |
| Rangos de cuadros a repetir elegidos a mano | Huella por cuadro (`tools/blender/mc_cuadros.py`) y por plano (`planos.json`) |
| `test-1.0-mc`: premisa en `0:10`, cola de ~2 s, `#animation` en título (`30 %` TV) y `0,03 %` comentarios | Premisa ≤ 5 s, 28–34 s, corte seco, sin `#animation`, comentario fijado al publicar y tracking con Ask Studio |
| `ep03`: la puerta del cerco desapareció y una cerca se movía como si fuera la puerta | Los bloques se mueven como en el juego: solo gira la puerta sobre su poste (`puerta()` en `ep03-memoria-puerta/blender/shots.py`); `check_scene.py` sigue las puertas que se mueven |
| Pauta *Spider-Verse* a 24 fps (`C2` = 12 poses/s en todo) se sentía demasiado *choppy* | Subido el proyecto por defecto a **30 fps** (`suite.json`, `mc_episode.look`, `mc_shots.py`, `episodes/_template/edit/montaje.json`) y calibrada `cadencia-variable.md`: `C1` en acción/desplazamiento y `C2` (15 poses/s) selectivo en poses/remates, estilo `@skitlessq` |
| `ep04-sift`: el líquido del mod era un degradado inventado | Se lee en el mod y en el pack: textura, cuadros, escala, transparencia y partículas (`mc_sift.ichor_material`) |
| `ep04-sift`: el Singer salía detrás del marco; en el mod sale del centro del piso del portal, con su propia animación | Antes de animar una aparición se busca en las clases dónde nace la entidad y qué animación usa |
| `ep04-sift`: la boca del Sniffer se abría bajo la nariz | El corte de una pieza sigue la línea pintada en la textura; se cuentan los píxeles antes de partir el modelo |
| `ep04-sift`: Steve parecía enterrado y el rótulo lo tapaba | `cuclillas` y la regla de «Encuadre y rótulo» |
| `ep04-sift`: luz de frente, fondo sin aire y rayos de color plano | `mc_look.activa` y `emisor` |
| `ep04-sift`: salpicaduras de cuadros lisos junto a partículas con textura | `mc_look.burst`: todas con textura del juego y el mismo píxel |
| `ep04-sift`: el bisel del look redondeaba a personajes y mobs | `mc_look.biselar` a 0,003 bloques y un solo corte: arista cortante, como en los tráilers |
| `ep04-sift`: la armadura ocultaba las cejas | Casco con la franja de la frente dos píxeles más corta (`mc_mobs.armadura`) |
| `ep04-sift` v6: la escena del Deep Dark iba apurada (7,8 s para ocho acciones) | 14 s, y la pregunta 3 de «Antes de enseñar un borrador» |
| `ep04-sift` v6: Steve dormía sobre una lana; la cama roja se perdía en el suelo rojo | Cama del juego en amarillo, con `mc_world.bloques`; pregunta 4 |
| `ep04-sift` v6: el Blub aparecía detrás de Steve como a propósito, y el susto lo arrastraba a la pared | Pregunta 2; `mc_pasos.clava`; `check_scene.py` da AVISO si resbala |
| `ep04-sift` v6: la pierna atravesaba un bloque del Corrupted Sift | `check_scene.py` mira también el terreno del save y da AVISO |
| `ep04-sift` v6: dos Blub a la vez, porque `vis` no oculta un mob entero | `for o in b.meshes: vis(o, tramo)`; dos copias en el mismo sitio dan AVISO |
| `ep04-sift` v7: parpadeaba la pata de la cama. Le faltaba una cara y por el hueco se veía la de atrás, pegada a la pared | `mc_world.bloques`, separada 0,005; AVISO por las dos causas. `python tools/blender/mc_world.py` comprueba sus 30 caras |
| `ep04-sift` v7: corte raro en 1:01 entre dos tomas con la misma cámara | `mc_shots.py borrador` compara el último cuadro de cada toma con el primero de la siguiente |
| `ep04-sift` v7: el portal se cortaba con las partículas en el aire | AVISO si 12 o más piezas nacen en los últimos 10 cuadros |
| `ep04-sift` v8: las almas y burbujas del ichor faltaban en cinco planos | AVISO si se ve ichor y el plano no suelta nada |
| `ep04-sift` v8: la pradera iba a 30–48 s/cuadro en T4 por sombras translúcidas | AVISO de lo translúcido que da sombra; un cuadro de cada plano antes de Colab |
| `ep04-sift` final: el Blub tras la ventana del refugio salía casi negro (8 y 19) | Comparar un cuadro final antes de Colab; luz dedicada (`asoma` en `refugio.py`) |
| `ep04-sift` v7: Steve en el piso se movía a los 6 cuadros de empezar la toma | AVISO de arranque en falso; 20 cuadros de silencio |
| `ep04-sift` v7: el rescate del charco flotaba | Pregunta 1; modelo en `c10` de `ep04-sift/blender/amistad.py` |
| `ep04-sift` v7: el Blub ladeaba la cabeza en un solo cuadro | Dar ese valor en cada cuadro del tramo (`va`); AVISO de salto |
