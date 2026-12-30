# Reglas de Historia, Storyboard, Lámina y Borrador

Módulo del [flujo común](../WORKFLOW.md). Léelo en los bloques **1 Historia**, **2 Storyboard** y **3 Animación**.

## Boceto animado *(decisión del usuario, 2026-12-25)*
- **Antes de construirlo se fija el lugar:** si es del mundo real (con coordenadas y save) o uno armado, y dónde cae cada acción. En `ep05-pechera` se armó una estructura y luego se cambió por la del mundo.
- Sirve para encontrar fallos de historia y de ritmo antes de dibujar la lámina y de animar. En `ep04-sift` se vieron con el primer borrador completo y hubo que rehacer los planos 5 a 16 y añadir tres.
- Lleva todas las tomas en orden, con su duración real, el lugar y la cámara colocados, y una pose por acción. Los personajes van de un sitio a otro en línea recta.
- No lleva ciclos de paso, gestos finos, caras, luces ni efectos, y no se pulen ahí. Se entrega diciendo qué se juzga y qué no.
- Se mira entero, sin parar, y se contesta: ¿se entiende sin explicarlo?, ¿cada uno llega a donde está?, ¿por qué hace lo que hace?, ¿alguna parte va apurada o sobra?
- Aprobado, la duración y el orden de las tomas quedan fijos. Si después cambia la historia, se corrige primero el boceto de esas tomas y luego la animación.
- Se salta en un video de una sola toma o de menos de 15 s, y se dice.

- **Texturas nuevas, de cerca, antes de enseñar la lámina:** un recorte a tamaño completo de cada bloque y objeto nuevo, comparado con el juego. La escalera de `ep05-pechera` costó tres vueltas.

## Una lista de cambios por versión *(decisión del usuario, 2026-12-25)*
- Al entregar un boceto o un borrador, el agente lo revisa antes entero y añade lo que vio. Después pide al usuario todos sus cambios juntos, con el segundo o el plano de cada uno.
- La lista se ordena así: **historia, ritmo, poses y detalles**. Se repite al usuario en ese orden, una línea por cambio, y se aplica en una sola versión nueva.
- Si un cambio de historia o de ritmo rehace una toma, sus poses y detalles esperan a que esa toma quede fija.
- Lo que el usuario mande mientras se trabaja entra en la misma versión. No se entrega una versión por cambio, salvo que la pida.

## Historia, lámina y borrador
- **Referencias medidas, no solo descritas:** por cada estilo nuevo, medir al menos 3 referentes reales (FPS, cortes/min, LUFS, curvas, tiempos y *spritesheets*) en `references/<nicho>-animation-patterns.md` y quitar cualquier adorno inventado que no esté en el brief ni en las referencias.
- **Licencias y assets faltantes:** revisar `sources.txt` y coordenadas/fuentes reales en la etapa 1. Si falta una textura, sprite, captura o sonido propio, **avisar y pedirlo/extraerlo antes de inventar un sustituto o descargarlo sin permiso**.
- **Estándar de acabado v3 (3 niveles de fidelidad):** prohibido entregar escenas planas (cajas sólidas sobre fondo liso) como producto final. Cada suite mantiene 1–3 *benchmarks* visuales aprobados compuestos sobre escena real (`preview`). Elegir el nivel adecuado: **1** (motion graphics nativo a **60 fps** con profundidad/grano/luz), **2** (híbrido con capturas/fotos propias licenciadas) o **3** (capa *hero* en motor 3D/compositing real — Blender/EffectCraft — cuando el objeto requiere volumen, reflejos y sombra física).
- **Prueba visual de 5 s (estilo nuevo o HyperFrames):** antes de animar el episodio completo, renderiza un tramo corto de ~5 s con el look real (fuentes, colores, íconos y ritmo) para validar la estética antes de invertir en todo el metraje.
- El usuario da el concepto y el agente inventa los cuadros.
- **Premisa antes del segundo 5 y primer frame sin sonido (Shorts):** el cuadro `0–1 s` debe mostrar ya lo raro, el beneficio o el conflicto reconocible sin audio (abrir con el momento más llamativo y explicarlo después), con movimiento desde el frame 1 y **cero aire muerto antes de la primera palabra** (salvo impacto visual/sonoro inmediato en `0,0 s`). La regla o promesa central queda clara en **≤ 5 s**.
- **Cadencia expresiva y montaje *snappy* con solape:** la cámara, las transiciones y el mundo corren fluidos al FPS completo (**`60 fps`** por defecto en UI motion puro; `24`/`30` en 3D cinematográfico o *live-action*). Si el estilo usa *holds* firmes o *replacement* en el protagonista, mantener la cámara continua (no bajar el FPS del archivo). Permitir que gráficos y *overlays* **se solapen cruzando el corte** (el siguiente entra en una pista superior antes de que salga el anterior).
- **Texto en escena vs. rótulo plano:** un texto o gráfico *integrado en el mundo* obedece perspectiva, luz, oclusión y desenfoque de fondo; un rótulo o subtítulo *para leer* va plano, fijo y nítido por encima de todo. No mezclar los dos papeles.
- **Duración sin relleno y cierre en seco:** cada Short dura lo que pida la historia y ni un segundo más. En entretenimiento/animación *faceless*, tras el remate, sin despedidas ni 1–2 s muertos. **Un solo CTA por video, nunca dos seguidos** *(2026-12-28)*: se elige en el brief según el episodio (una pregunta concreta sobre algo que se ve, «Comenta PALABRA» o «Sigue para…») y se anota en la columna `cta` de `retention-tracker.csv` para compararlo. En entretenimiento va encima del remate, sin pantalla aparte, dura ≤ 2 s y se corta en seco. Solo prometer algo si existe y se va a entregar.
- **Cero congelados accidentales y cero estancamiento visual:** todo *hold* > 0,8 s lleva cámara viva, progreso real (barra/reloj/arco) o respiración sutil, salvo pausa dramática intencional. Además, pasar `python ..\_shared\tools\tempo.py <borrador.mp4> --tail 1.2` en borradores de motion/launch (en `agency-video-suite`, `qa-export.ps1` ya lo integra automáticamente): `freezedetect` no atrapa tramos dormidos donde solo se mueve un reloj o una deriva mínima (referencia medida en `agency-video-suite`: `@itswylvo` ronda `17–23 %` de mediana de área cambiante y `< 1 %` en apenas `1 %` del video; un borrador que queda en `2–3 %` y `45 %` quieto necesita recomposición, no más drift).
- **Test de desnudez y ritmo interno (`cinetic`):** oculta el titular grande, congela la cámara y esconde el cursor; si solo queda un panel flotando, rediseña el plano. Dentro de una sola frase legible busca 2–3 evoluciones visuales y prepara la siguiente acción mientras el ojo termina de leer.
- **Un solo lugar de lectura y relojes separados:** nunca cruces dos titulares grandes con blur uno encima del otro; usa un único eje/línea base estable y desfasa los picos de luz, velocidad, foco y escena siguiente. En transiciones difíciles, valida los **5 cuadros clave** (*inicio → velocidad pico → costura oculta → primera lectura nueva → cola en movimiento*).
- **Grilla de pulso, rima visual y *grade* unificado (piezas de montaje/archivo/launch):** en videos guiados por música o con múltiples fuentes visuales, define **BPM + timestamps exactos por compás** y un mundo de color por bloque, justifica cada corte por **rima visual** (*misma silueta, mismo centro, misma dirección o mismo color*), alterna ráfagas rápidas con **1 pausa larga intencional**, registra cada asset real en `sources.csv` y aplica **un solo *grade*/acabado final** sobre todo el conjunto para que parezca una sola película.
- **Una sola cosa se mueve por golpe:** evita disparar cámara, cambio de pill, toast y texto compitiendo en el mismo segundo; el movimiento guía el ojo, no compite por atención.
- **Animar el recorrido, no ilustrar una palabra suelta (`@olisandrosalvatierra`):** evitar íconos genéricos por palabra (p. ej. «dijo dinero → moneda girando»); mostrar el mecanismo completo (**entrada → destino → neto**). No adelantar en pantalla ni en subtítulos el resultado antes de terminar la pregunta o premisa.
- Una corrección rehace solo lo afectado. Si se puede leer de dos formas, decir cuál se aplicó.
- Dos momentos con el mismo lugar y sujeto van en una toma continua. El corte se reserva para cambiar de lugar o rematar.
- **Los tiempos muertos son una decisión.** Una toma empieza en movimiento o con un silencio que cuenta algo (20 cuadros o más a 30 fps); unos pocos cuadros quietos antes del gesto parecen material sin recortar. Y termina cuando lo que se soltó (polvo, partículas, un objeto) ha caído. El cierre en seco vale para el remate final del video, no para cada toma.
- **Peso antes que fluidez.** Suavizar todas las curvas hace que el personaje flote. Un tirón, un golpe o una caída tienen causa, un contacto claro, aceleración y un final seco; lo suelto llega tarde.
- **Una sorpresa no se anuncia.** Lo que aparece queda a la vista por un movimiento que ya tenía otro motivo.
- La cámara no se frena ni va a saltos antes del corte.
- El remate se prepara para que se note a la primera: sonido previo, algo que lo señale y aire en el encuadre.
