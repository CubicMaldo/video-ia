---
name: storyboard
description: Storyboard obligatorio antes de crear una animación completa (escena, segmento o video). Primero escrito, luego un boceto animado para aprobar historia y ritmo, y después el usuario elige si el visual sale de la herramienta real o de generación de imagen. Úsalo al empezar cualquier animación o cuando pidan un storyboard.
---

# Storyboard antes de animar

Ninguna animación completa empieza sin storyboard aprobado. No aplica a retoques de algo ya aprobado (un easing, un color, un texto).

## Flujo

1. **Inventar y escribir.** El storyboard escrito va primero, en `episodes/<ep>/boards/`.
2. **Dar a leer y parar.** El usuario aprueba la historia o pide cambios. Todavía no se genera ninguna imagen.
3. **Hacer el boceto animado y parar.** El video entero con poses simples y sus tiempos reales; reglas en «Boceto animado» de `_shared/WORKFLOW.md`. En Minecraft, `mc_shots.py boceto`. Se aprueban la historia en movimiento y el ritmo.
4. **Preguntar cómo hacer el visual:**
   - **Real:** desde Blender, EffectCraft, HyperFrames, Minecraft/Flashback o la herramienta del proyecto. Más lento y pesado, pero lo que se aprueba es lo que sale.
   - **Generación de imagen:** rápido, sirve para historia, poses y composición; el acabado no será el final.
5. **Generar el visual** como una sola lámina y esperar aprobación. Aprobada, se escribe «Para animar» en `brief.md` y la sesión termina.
6. **Animar siguiéndolo de cerca**, en una sesión nueva («Sesiones» en `_shared/WORKFLOW.md`). Si algo cambia, se actualiza el cuadro y se vuelve a aprobar. Al terminar, comparar el render con cada cuadro.

## Tomas y cortes a la vista

La lámina deja ver, sin explicarlo aparte, qué cuadros son la misma toma y dónde hay corte, con el segundo en que empieza y termina cada toma (pedido del usuario, 2026-12-24). En Blender lo dibuja `mc_shots.py lamina`; con otra herramienta o imagen generada, se añade la misma barra sobre los cuadros. El storyboard escrito lo dice también: «misma toma que el 6» o «corte».

La lámina también tiene que dejar ver los fallos de historia y de espacio antes de animar (pedido del usuario, 2026-12-24: en `ep04-sift` los descubrió en el borrador porque la lámina no los enseñaba). Una fila por toma, con:

- **Cómo empieza y cómo termina,** además de las claves. El final de una toma y el principio de la siguiente se miran juntos.
- **Recorrido visto desde arriba:** dónde está cada personaje, por dónde va, dónde queda la cámara y los elementos que importan (charco, puerta, portal).
- **Enlace con la toma anterior:** cuánto tiempo pasó y cómo llegó cada uno. Si no se puede escribir en una línea, falta una escena.
- **Qué quiere cada personaje** en esa toma. Así se nota un cambio de actitud sin motivo, como aceptar a quien venía rechazando.

En Blender lo hace `mc_shots.py lamina` y avisa de los saltos sin explicar. En otra herramienta se dibuja a mano el mapa y se escriben el enlace y lo que quiere cada uno.

## Corregir la lámina o el borrador

- Todos los cambios de una versión van en una sola lista: historia, ritmo, poses y detalles («Una lista de cambios por versión», `_shared/WORKFLOW.md`).
- Vuelve a renderizar solo los cuadros afectados, no la lámina entera.
- Si la corrección se puede leer de dos formas (girar o reflejar), di cuál aplicaste.
- Dos momentos con el mismo lugar y personaje van en una toma continua. Corta para cambiar de lugar o para rematar.
- Un gag final que el usuario solo nota tras varias vistas necesita preparación: sonido previo, una mirada que lo señale y espacio en el encuadre.

## Delegar

El encargo es corto: concepto, datos verificados y restricciones. No se dictan cuadros ni se entrega el guion o las tomas de una versión anterior. El agente piensa la historia, la escribe y de ahí saca las imágenes. El paso 4 lo pregunta el agente principal; el delegado no puede.

## El storyboard escrito

La idea en dos líneas y un cuadro por momento clave. Cada acción importante tiene pose inicial, pose clave y pose final. Por cuadro: número y tiempo, pose y composición (punto focal), cámara, acción hasta el siguiente, texto, voz o SFX y transición.

- **Test del cuadro 1 (Shorts):** el frame 0–1 s debe leerse **sin sonido**; alguien tiene que ver qué pasa y por qué es raro o interesante antes de que hable la voz. Si el arranque es un plano neutro o una caminata normal, abre con el momento más fuerte y explícalo después. Debe haber movimiento desde el frame 1 y **cero aire muerto antes de la primera palabra** (salvo impacto visual/sonoro inmediato en `0,0 s`).
- **Un solo trabajo por visual (*One Job Rule*):** cada imagen, captura o B-roll cumple una sola función: **`Prove it`** (persona, producto, lugar o dato real → **siempre fuente real verificada y con licencia**, nunca generada ni inventada), **`Set the feeling`** (atmósfera/emoción), **`Show the contrast`** (antes/después) o **`Just me`** (sin visual extra: conectores, explicaciones breves y, cuando haya cámara/cierre hablado, la última línea). Sin trabajo claro, no hay visual.
- **Palabra exacta, *callbacks* y color fiel:** el visual entra en la **palabra exacta** que lo nombra, no al empezar la oración. Si una línea posterior retoma un momento u objeto previo, **reusa el mismo visual** en lugar de crear uno nuevo. Cuando el *payoff* dependa del color real (ej. cambio de color o estado), **no** apliques un filtro/estilo global encima.
- **Cierre sin cola muerta (Shorts *faceless*):** «Comenta PALABRA» (o a veces «Sigue para ver más», ≤ 2 s) va encima del remate y se corta en seco (≤ 0,5 s tras la última palabra/golpe); no dejar 1–2 s extra de silencio ni poses largas que disparen el *swipe* antes del final.

## El visual

- **HyperFrames:** `_shared/skills/hyperframes/references/storyboard.md`.
- **Blender:** bloquear poses y cámaras y renderizar solo los keyframes (`blender -b escena.blend -o //boards/f_#### -f 1,45,90`), con backup previo.
- **EffectCraft, FigCraft u otra:** un fotograma por momento clave con los elementos reales.
- **Minecraft real:** captura desde cada cámara.
- **Generación de imagen:** sin slop y solo cuando no exista fuente real o captura propia (nunca para sustituir una prueba `Prove it`). Dirección visual por escrito con una *style line* breve (≤ 30 palabras, derivada de `references/`, `AGENTS.md` e `_shared/IMPECCABLE-VIDEO-FLOOR.md`). Las referencias fijan apariencia y estilo, no encuadres. Máximo una generación y una corrección salvo que el usuario pida más.

## Hallazgos (episodio del Creeper, 2026-12-20)

- Dictar los cuadros y pasar el guion dio una copia de lo ya hecho. El encargo corto dio una historia nueva, con un motivo que el jugador quiere proteger (un pastel) y un final en bucle.
- **Pocos datos en pantalla.** Precisiones como `Normal` bajo el daño delatan el pipeline de IA. No se ponen, aunque `facts.md` las registre; el dato que sí salga debe ser exacto.
- Un recurso visual enseñado una vez se repite: el anillo de 3 bloques vuelve para el de 7, en vez de una línea recta.
- Los rótulos no necesitan `¡` de apertura.
- La imagen generada se revisa a tamaño completo: salió `40` por `43`, pasteles y personajes duplicados, y la miniatura no lo mostraba.
- Canva no devolvió enlace; la lámina queda en los archivos subidos de la cuenta.
