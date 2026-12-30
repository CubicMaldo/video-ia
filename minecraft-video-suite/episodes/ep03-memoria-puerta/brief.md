# Brief del Episodio: ep03-memoria-puerta

Flujo: `_shared/WORKFLOW.md` y `docs/WORKFLOW.md`. Modelo: `episodes/test-1.0-mc`.

## Estado

Marcar solo cuando el usuario apruebe, con la fecha.

- [x] Historia (guion y storyboard escrito): aprobada el 2026-12-22
- [x] Lámina: aprobada el 2026-12-22
- [x] Animación en borrador: aprobada el 2026-12-22 (v3)
- [x] Borrador limpio en el timeline: aprobado el 2026-12-22
- [x] Sonidos de Minecraft: aprobados el 2026-12-22
- [x] Sonidos externos y música: aprobados el 2026-12-22, con los cambios del usuario en el timeline
- [x] Montaje en FilmCraft: aprobado el 2026-12-22
- [x] Render final limpio, en lugar del borrador: aprobado el 2026-12-22
- [x] Exportar: pedido y hecho el 2026-12-22, con y sin la canción
- [x] Publicado: 2026-12-22 (según `retention-tracker.csv`; falta título usado y enlace)

## Datos

- **Título provisional:** ¿A qué iba yo?
- **Audiencia:** jugadores de Minecraft que alguna vez salieron de casa y olvidaron a qué iban
- **Formato:** Short 1080x1920 a 24 fps, 11–14 s (corto como el original: lo pidió el usuario y gana sobre los 28–34 s de la suite)
- **Idioma y narrador:** español latino, sin voz; el texto de delante es un rótulo plano y el de detrás está en la escena
- **Tono:** humor seco, de actuación y timing
- **Tema (una idea):** efecto puerta: al cruzar el arco, la última línea del texto se queda dentro de la casa
- **Promesa / pregunta central:** ¿se dará cuenta de que la respuesta está justo detrás de él?
- **Hook elegido:** Steve sale corriendo bajo el texto completo y, a los 1,5 s, la última línea se queda dentro de la casa, al revés
- **Cierre / Payoff:** vuelve por el dato, lo recuerda, sale y lo pierde otra vez; corte en seco y bucle
- **Escenas 3D (Blender):**
  1. Salón, mirando hacia fuera por el arco (tomas 1 y 3)
  2. Camino exterior, mirando hacia el arco (tomas 2 y 4)
- **Motion graphics (solo si el usuario los aprueba):** el rótulo de delante
- **Referencias específicas:** `references/reel-kuientor.mp4` y `references/reel-tira.jpg` (solo local); encuadres previos en `references/*.jpg`

## Voz guía

No aplica: video sin voz ni subtítulos.

## Escena (medida en Blender el 2026-12-22)

`blender/house_world_optimized.blend`, con las 219 texturas empacadas. No está en git (78 MB). Origen en la casa; +Y va hacia fuera.

- **Arco:** hueco de 3 bloques, de x=-1 a x=2, y 4 de alto, entre y=-6,5 y y=-3,5.
- **Cerco:** está en y=-5,5, no en -4,0, y es de roble oscuro, no de abeto. Mide unos 0,9 de alto.
- **Linterna:** cuelga en (0,5, -5,5), de z=3,06 a z=3,81.
- **Suelo:** alfombra roja hasta y=-9; madera de y=-8,5 a -5,5; pasto y camino de tierra desde y=-5,5. Entre y=-8,5 y -6,5 el paso tiene 7 bloques de ancho.
- **Encuadre exterior:** con la Cámara 2 en y=13 y 24 mm, el arco ocupa cerca del 20 % del ancho (unos 215 px de 1080). Ahí el texto espejado no se puede leer: hay que acercar la cámara o usar un lente más largo. Resuelto acercando la cámara: medidas en `boards/storyboard.md`.
- **En el Reel:** la puerta ocupa cerca del 40 % del ancho en la toma larga, el personaje tapa parte del texto espejado y el texto del frente queda por delante de todo.

## Lámina (aprobada el 2026-12-22)

- **Rótulo de delante:** `edit/rotulo-completo.png` y `edit/rotulo-corto.png` (1080x1920, transparentes). Tramos en `edit/rotulos.json`; `mc_shots.py` los pone encima de lámina y borrador, y el render sale sin ellos. Se rehacen con `edit/textos.py`.
- **Texto de detrás:** 2,75 bloques de ancho dentro (el arco mide 3) y 3,5 fuera, al 85 % de opacidad. El desenfoque va en la imagen, así que se ve igual en Colab.
- **Luz:** el sol cambia de lado en cada corte: de frente a la fachada en las tomas 2 y 4, de lado sobre la colina en las 1 y 3. Una luz cálida en el pasillo, detrás de Steve, lo separa de la madera.
- **Roble:** en x=-4, y=31 (en y=34 la ladera tapaba el tronco).

## Borrador de animación (aprobado el 2026-12-22)

- **Aprobado:** `exports/borrador-animacion-v3.mp4` (11,5 s, 276 cuadros, sin sonido).
- **Puerta del cerco:** cerrada al empezar; Steve la abre de golpe en el cuadro 20 y las hojas rebotan hasta el corte (cuadro 36). Es el punto para su sonido.

## Peticiones y cambios

Una fila por corrección del usuario. Si puede repetirse, también va al flujo o a una herramienta.

| Etapa | Qué pidió | Qué se hizo | Dónde quedó |
| :-- | :-- | :-- | :-- |
| Historia | El texto de delante se ve raro, como un objeto de la escena: tiene que parecer un texto normal de video desde el inicio | Pasa a rótulo plano, fijo en pantalla y por encima de todo. Se hace en la lámina | `boards/storyboard.md`, «Los textos» |
| Historia | El texto incompleto del fondo no debe aparecer hasta que le toca | Toma 1 sin texto al fondo; el de detrás empieza en la toma 2 | `boards/storyboard.md`, toma 1 |
| Historia | El texto de detrás va con desenfoque, para que no se note tanto, como en el Reel | Desenfocado, más pequeño y algo transparente. Se ajusta en la lámina | `boards/storyboard.md`, «Los textos» |
| Historia | Aprueba la madera («vamos a buscar madera o algo así») | Queda «a farmear madera:», con el hacha | `script.md` |
| Lámina | «aplica las texturas barebones» (2026-12-22) | Mundo, Steve (el de siempre, en versión Bare Bones) y hacha pasan de vanilla a Bare Bones. Camas, cofres y carteles siguen en vanilla: no salen en cámara | `blender/shots.py`, `barebones()` |
| Lámina | Líneas más cortas: «Tu memoria cuando / sales de tu casa / a farmear madera:» | Cambiadas en los dos textos | `edit/textos.py`, `script.md` |
| Lámina | Fuente pixel, contorno más grueso sin caja, rótulo más grande (75–82 % del ancho) y más arriba | 79 % del ancho, 112 px de margen, de 1131 a 1419 px | `edit/textos.py` |
| Lámina | Texto espejado más grande, casi del ancho del arco, a la altura del pecho, y visible también afuera en la toma 3 | 2,75 de los 3 bloques del arco, entre la cara y el pecho; más abajo lo taparía el rótulo. En la 3 va sobre la pradera | `blender/shots.py`, `texto()` |
| Lámina | Steve más grande, cámara centrada en el arco, luz detrás, cielo más azul con 1–2 nubes | Cámaras en el eje del arco, la de fuera más cerca; luz cálida en el pasillo; dos nubes | `blender/shots.py` |
| Lámina | Hacha y silueta desde el cuadro 0; primer corte entre 1,4 y 1,7 s | Empieza con el hacha en alto; corte en 1,5 s | `blender/shots.py`, `c01()` |
| Lámina | Visera que no parezca saludo, pupilas hacia el hacha y «madera:» legible con las manos en la cabeza | Poses y caras de los cuadros 5, 6 y 7 | `blender/shots.py`, `c02()` |
| Lámina | «dale un poco mas blur a los textos cuando son los del fondo» | Desenfoque del texto de detrás de 0,38 a 0,62; el rótulo no cambia | `edit/textos.py`, `BORROSO` |
| Borrador | La puerta del cerco se perdió y la cerca derecha rebotaba de forma rara (v2) | Vuelve la puerta de la casa, con dos hojas que se abren como en el juego; las cercas quedan fijas. En la toma 3 Steve se detiene ya dentro, pasada la puerta | `blender/shots.py`, `puerta()`; `check_scene.py` ahora sigue las puertas que se mueven |
| Flujo (2026-12-22) | Montar sonidos y edición sobre el borrador, y renderizar la animación al final | El borrador v3 queda como video provisional del timeline; el render de Colab lo sustituye con el mismo nombre | `_shared/WORKFLOW.md`, `docs/WORKFLOW.md`, `edit/montaje.json` |
| Sonido (2026-12-22) | «la música será la misma del video que pasé como referencia» | Sacada del Reel y montada en dos tramos: cuadros 1–86 y 189–276. **PROVISIONAL: sin licencia.** Instagram la muestra como «Audio original» de @kuientor, sin nombre de canción. Antes de exportar para publicar hay que tener permiso o licencia, o cambiarla. Alternativas CC BY 3.0 (piden crédito), sin probar: «Epic Hip-Hop» (Soundrider/Dope) y «Bass&Beats (extract)» (BrunoXe) | `edit/musica.py`, pista Música |
| Sonido (2026-12-22) | Ajuste propio tras aprobar la capa de Minecraft | Los dos clips de la puerta (cuadro 20) bajan 3,5 y 7 dB: sumados pasaban de 0 dB. Un golpe externo le devuelve el peso | `edit/sfx_minecraft.py`, `edit/sfx_externos.py` |
| Sonido (2026-12-22) | «la música del inicio corra hasta 00:00:03:14 y la otra arranque en 07:20» | Tramos en los cuadros 1–86 y 189–276; la segunda entra con la cara de sorpresa. Los sonidos no se mueven | `edit/musica.py` |
| Sonido (2026-12-22) | «la música está muy baja y los sonidos están muy altos» | Música +5 dB; sonidos −6 dB, salvo los gestos del silencio, que ya eran flojos | `edit/musica.py`, `edit/sfx_minecraft.py`, `edit/sfx_externos.py` |
| Sonido (2026-12-22) | La música suena rara; según el usuario es «Place», de Playboi Carti. La primera línea del artista tiene que pegar cuando Steve se da cuenta | Sin compases repetidos. La voz entra en 07:20 (cuadro 189). El Reel no trae más: el inicio acaba en 02:13 (se pidió 03:14) y el final queda sin música desde 09:17. **Pendiente: la canción completa**, y su permiso antes de publicar | `edit/musica.py` |
| Sonido (2026-12-22) | Entrega la canción: «Place», de Playboi Carti | Dos tramos seguidos: 00:00–02:14 (ahí empieza el silencio propio de la canción, no en 03:14) y 07:20 hasta el final, con la primera línea en 07:20. Reemplaza lo sacado del Reel. **Sin licencia: resolver antes de publicar** | `edit/musica.py`, `edit/place.mp3` (fuera de git) |
| Sonido (2026-12-22) | «hice cambios, aprobado»: editado por el usuario en FilmCraft. **Su versión manda; no regenerar la música ni vaciar pistas** | Música: el MP3 de Descargas directo, cuadros 1–173 y 182–276; calla en 02:17, el ritmo vuelve en 07:19 y la voz entra cerca de 09:03. Quitó el aire externo del hacha del cuadro 202. En las tomas 2 y 4 añadió los dos puntos «:» solos bajo el rótulo corto, con `rotulo-completo.png` enmascarado en la pista Subtítulos | `edit/ep03-memoria-puerta.fcproj`; `edit/musica.py` ya no coincide |
| Sonido (2026-12-22) | «bájale a los sound effects cuando hay música y déjalos como están cuando no» | Los que suenan con música bajan 6 dB con la ganancia del clip; los del silencio (cuadros 87 a 181) quedan igual | Timeline |
| Pendiente para Montaje | Medido al cerrar el bloque | El pico suma +0,6 dB: hay que controlarlo en el master. El proyecto usa el MP3 desde `Downloads`: no moverlo ni borrarlo. «Place» sigue sin licencia | Montaje y render |
| Montaje (2026-12-22) | «si marca de agua pero al 20%» | `@cubic.tron` en «Minecraft ES» Bold, 46 px, centrada a 1480 px (50 px más abajo que en `ep02`, porque aquí el rótulo llega a 1419) y al 20 %, los 276 cuadros | Pista «Marca de agua» del timeline |
| Montaje (2026-12-22) | «si enlaza» la canción | El proyecto usa `edit/place.mp3` (fuera de git) en lugar del MP3 de `Downloads`. Mismos cortes | Pista Música |
| Render (2026-12-22) | «Lanza el render», tras ver la prueba de Colab. Si la L4 falla 3 veces, T4 | Prueba de los cuadros 157 a 180: el interior sale más oscuro que en el borrador e igual que en la lámina, porque el borrador no usa *raytracing*. Se renderiza así, sin tocar la escena | `blender/render_prueba/`, `blender/render_colab/` |
| Exportación (2026-12-22) | «apruebo, exporta el video para youtube, tiktok e instagram» | Un master 1080x1920 para las tres (H.264 CRF 14, −14 LUFS, −3,2 dBTP) y otro con la misma imagen y sin «Place», con los sonidos al mismo nivel, para poner la canción desde la biblioteca de cada app. **«Place» sigue sin licencia** | `exports/ep03-memoria-puerta_youtube.mp4`, `exports/ep03-memoria-puerta_sin-cancion.mp4` |
| Historia | Aprueba lo principal, sin comentar el roble ni el tipo de lámina | Se sigue lo recomendado: un roble en la colina y lámina en Blender | `boards/storyboard.md` |
