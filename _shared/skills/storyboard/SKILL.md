---
name: storyboard
description: Storyboard obligatorio antes de crear una animación completa (escena, segmento o video). Primero escrito, luego el usuario elige si el visual sale de la herramienta real o de generación de imagen. Úsalo al empezar cualquier animación o cuando pidan un storyboard.
---

# Storyboard antes de animar

Ninguna animación completa empieza sin storyboard aprobado. No aplica a retoques de algo ya aprobado (un easing, un color, un texto).

## Flujo

1. **Inventar y escribir.** El storyboard escrito va primero, en `episodes/<ep>/boards/`.
2. **Dar a leer y parar.** El usuario aprueba la historia o pide cambios. Todavía no se genera ninguna imagen.
3. **Preguntar cómo hacer el visual:**
   - **Real:** desde Blender, EffectCraft, HyperFrames, Minecraft/Flashback o la herramienta del proyecto. Más lento y pesado, pero lo que se aprueba es lo que sale.
   - **Generación de imagen:** rápido, sirve para historia, poses y composición; el acabado no será el final.
4. **Generar el visual** como una sola lámina y esperar aprobación.
5. **Animar siguiéndolo de cerca.** Si algo cambia, se actualiza el cuadro y se vuelve a aprobar. Al terminar, comparar el render con cada cuadro.

## Delegar

El encargo es corto: concepto, datos verificados y restricciones. No se dictan cuadros ni se entrega el guion o las tomas de una versión anterior. El agente piensa la historia, la escribe y de ahí saca las imágenes. El paso 3 lo pregunta el agente principal; el delegado no puede.

## El storyboard escrito

La idea en dos líneas y un cuadro por momento clave. Cada acción importante tiene pose inicial, pose clave y pose final. Por cuadro: número y tiempo, pose y composición (punto focal), cámara, acción hasta el siguiente, texto, voz o SFX y transición.

## El visual

- **HyperFrames:** `_shared/skills/hyperframes/references/storyboard.md`.
- **Blender:** bloquear poses y cámaras y renderizar solo los keyframes (`blender -b escena.blend -o //boards/f_#### -f 1,45,90`), con backup previo.
- **EffectCraft, FigCraft u otra:** un fotograma por momento clave con los elementos reales.
- **Minecraft real:** captura desde cada cámara.
- **Generación de imagen:** sin slop. Dirección visual por escrito (referencias, `AGENTS.md`, `_shared/IMPECCABLE-VIDEO-FLOOR.md`, pacing y foco). Las referencias fijan apariencia y estilo, no encuadres. Máximo una generación y una corrección salvo que el usuario pida más.

## Hallazgos (episodio del Creeper, 2026-12-20)

- Dictar los cuadros y pasar el guion dio una copia de lo ya hecho. El encargo corto dio una historia nueva, con un motivo que el jugador quiere proteger (un pastel) y un final en bucle.
- **Pocos datos en pantalla.** Precisiones como `Normal` bajo el daño delatan el pipeline de IA. No se ponen, aunque `facts.md` las registre; el dato que sí salga debe ser exacto.
- Un recurso visual enseñado una vez se repite: el anillo de 3 bloques vuelve para el de 7, en vez de una línea recta.
- Los rótulos no necesitan `¡` de apertura.
- La imagen generada se revisa a tamaño completo: salió `40` por `43`, pasteles y personajes duplicados, y la miniatura no lo mostraba.
- Canva no devolvió enlace; la lámina queda en los archivos subidos de la cuenta.
