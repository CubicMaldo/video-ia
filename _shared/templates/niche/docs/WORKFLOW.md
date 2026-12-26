# Flujo propio del nicho

Etapas, aprobaciones, ahorro de contexto y reglas universales: [`../../_shared/WORKFLOW.md`](../../_shared/WORKFLOW.md), **léelo primero**. Aquí va solo lo propio de este nicho.

Documentos obligatorios de este nicho:
- Patrones medidos de referencias: [`../references/animation-patterns.md`](../references/animation-patterns.md)
- Librería de piezas aprobadas: [`PIEZAS.md`](PIEZAS.md)
- Piso Anti-Slop y estándar v3: [`../../_shared/IMPECCABLE-VIDEO-FLOOR.md`](../../_shared/IMPECCABLE-VIDEO-FLOOR.md)

## Valores por defecto

- **Formato, orientación y duración objetivo:** *(p. ej. 9:16 1080×1920 o 16:9 1920×1080; duración calibrada con `retention-tracker.csv`)*
- **FPS por defecto:** *(`60 fps` para UI motion puro; `24`/`30 fps` para 3D cinematográfico o live-action)*
- **Motor visual principal:** *(HyperFrames / Blender / FilmCraft / captura real)*
- **Idioma, narrador y tono:**
- **Subtítulos (`assets/subtitulos.json`, según las referencias):**

## Niveles de fidelidad visual

| Nivel | Cuándo aplica | Herramienta | Acabado mínimo |
| :-- | :-- | :-- | :-- |
| 1. Nativo | Piezas rápidas / UI / motion tipográfico | Motor ligero del nicho (`60 fps` en UI) | Luz/textura sutil, profundidad, cero cajas planas sobre fondo liso |
| 2. Híbrido | Producto real, capturas o B-roll | Motor ligero + assets propios licenciados | Verificación de `sources.txt` y datos reales en `facts.md` |
| 3. Hero | Escenas insignia que exigen volumen, luz física o actuación | Blender / EffectCraft / rodaje real | Capa *hero* renderizada en motor real (no simulada con formas planas) |

## Benchmarks visuales aprobados (`preview`)

- *(Añadir 1–3 capturas o `contact-sheet` compuestas sobre escena real que fijen la vara mínima antes de producir en serie.)*

## Licencias, datos y controles automáticos

- **Auditoría de etapa 1:** revisar `sources.txt`, permisos de música/fotos y veracidad de datos/coordenadas antes del storyboard.
- **Música sin licencia:** marcar `PROVISIONAL: sin licencia` y exportar también `<ep>_sin-cancion.mp4`.
- **Regla de los 2 fallos:** todo error corregido 2 veces se convierte en comprobación automática en `tools/`.

## Errores que ya pasaron

| Qué pasó | Qué lo evita ahora |
| :-- | :-- |
