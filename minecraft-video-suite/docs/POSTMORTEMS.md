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
| `ep04-sift` (26-12-26): en TikTok quedó portada oscura de cueva (`75` vistas) frente a portada brillante de Frijol en IG (`6.2K → 49K`); resubido con portada luminosa y gancho en texto subió a `49K` | Abrir y portadear siempre con luz, sujeto claro y 1–2 palabras; ver [docs/ESTADISTICAS.md](ESTADISTICAS.md) |
| `ep04-sift` (26-12-26): 1ª persona seca subió apertura a `82.7%` (vs. `67.8–69.4%` en 3ª), pero un comentario acusó de «IA» al no verse Blender hasta el final del caption | Preferir 1ª persona seca en `ep05+` y sacar un mini-BTS de Blender (15 s) / visibilidad temprana de «animado en Blender» |
| `ep04-sift` (26-12-26): dudas virales en TikTok sobre si el ichor cura o daña (`221` y `43` likes) | Verificado en `IchorRegeneration.class` (`mielon-s-the-sift-2.0.6`): daña sin encantamiento (atraviesa armadura), no hace efecto con `Soul Absorption I`/inmunes (`blub`), regenera con `Soul Absorption II` en pechera |
| `ep04-sift` publicado: rayos de luz cortados en el aire en 1:09 y 1:17 (planos 22 y 13). Medían 13 bloques y la cámara abierta, o al abrirse, descubría la punta | `mc_look.haces` los alarga a 200 bloques; `check_scene.py` da AVISO si la punta entra en cuadro en algún momento de la toma, también al construir la escena final. En la entrada (22) además sobraban: la situación `pradera` ya no lleva rayos |
| `ep05-pechera` v1: Steve y Frijol daban casi una vuelta entera para girar un poco | `check_scene.py` avisa del giro por el lado largo; `mc_mobs.superpone` va siempre por el corto |
| `ep05-pechera` v1: los mobs arrancaban y frenaban en seco, y las reacciones de Steve iban un 45 % más seguidas que en `ep04-sift` | `mc_mobs.superpone` suaviza las claves sueltas; planos más largos |
| `ep05-pechera` v1: el mapa volaba solo hasta las manos | `puno` de `bosque.py`: el objeto sale de donde está el puño en cada cuadro |
| `ep05-pechera` v1: el hueco de la ventana no caía en la cuadrícula y se tapó con tablas estiradas | `VANO` entero y marco de bloques completos (`comun.py`) |
| `ep05-pechera` v2: el humo de muerte del Stalker desaparecía de golpe (0:42), y las salpicaduras grandes de los planos 1, 3 y 8, en el aire | `humo` y `gotas` de `comun.py`; `check_scene.py` avisa si cinco o más partículas desaparecen a la vez en el aire |
| `ep05-pechera` publicado (29-12-26): YouTube cayó ~50 % a 26 h (`4,620` vs `ep04`), `AVD` bajó `74% → 54%` y **TV `1:27 → 1:06` (−21 s)** mientras TikTok subió >2× (`62.6K` en 21 h). El video quedó **−34 % más oscuro** (`luma 57.6`, **`67 s` oscuros seguidos**) y **−25 % menos saturado** (`57.7`) | Regla en `docs/WORKFLOW.md`: luma media **`≥ 80`**, sat **`≥ 70`**, máx. **`20 s`** oscuros seguidos (`luma < 70`). Aviso automático en `qa-export.ps1` vía `suite.json` (`minAvgLuma: 70`, `maxDarkRunSec: 20`) |
| `ep05-pechera` publicado: v2 alargó planos a `119.8 s` (`12` planos de `10.0 s` prom.; `51.8 s` en guarida con solo 4 planos; `9.0` cortes/min y `29.6` frases/min vs `13.1` y `40.8` en `ep04`) | Volver a **`85–105 s`**, planos **`≤ 6–7 s`**, **`≥ 12`** cortes fuertes/min y **`≥ 38–40`** frases/min en series |
| `ep05-pechera` publicado: `0:00–0:03` tuvo colisión de subtítulos (*«Ni con netherita» / «sobrevives»*) sobre la barra de corazones y rótulo `NO TE SALVA` sin *netherite*; `0:04–0:09` pasó 5 s de espaldas en el cuarto oscuro (`luma 30–41`), subiendo el descarte (`12.7% → 17.9%`) | Revisar frame `0–90` y `0–9 s` sin colisión entre subtítulos, corazones y rótulo (el rótulo debe entenderse solo); sin 5 s oscuros de espaldas tras el gancho |
| `ep05-pechera` publicado: subió a YouTube con **`0/500` tags**, sin `#minecraft` en título y `ep05 → ep04` sin video relacionado; Search (`2.3%`) se llenó de ruido (`anime`, `dibujos animados`, `blasphemous`) | Checklist obligatorio de publicación YT en `docs/WORKFLOW.md`: título limpio sin CTA + `#minecraft`, tags `300–450/500`, descripción con mod + «Animación hecha en Blender» y video relacionado bidireccional |
| `ep05-pechera` IG/TT (29-12-26): en Instagram subió **+80 %** guardados/1K (`308` / `10.36`) y **+28 %** compartidos/1K (`4.40`), pero **`vistas/espectador` bajó `1.61× → 1.49×` (−7.5 %)** y en TT bajó `%` completo (`28.1% → 25.2%`) por los `120 s` y `67 s` oscuros | Mantener `85–100 s`, luz `≥ 80` RGB, planos `≤ 6–7 s`, **loop real al cuadro 1** + 1 detalle pausable de `1 s` para llevar IG a `≥ 1.70×` |
| `ep05-pechera` IG/TT (29-12-26): el CTA genérico **`Comenta FRIJOL`** apenas movió comentarios (`0.24/1K` en IG; ausente en top de palabras de TT) y el caption de IG perdió **`#thesift`**, **`#blub`**, crédito del mod y **`2027`** | Ligar el *follow* al ***cliffhanger*** (para subir conversión a `500` seg. en IG y desbloquear Trial Reels), usar **pregunta de debate** en caption + comentario fijado y conservar keywords del mod (`#minecraft #thesift #blub #minecraftespañol`) |
