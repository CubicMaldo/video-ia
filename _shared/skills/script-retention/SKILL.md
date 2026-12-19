---
name: script-retention
description: Paso I del método SCRIPT. Lee el guion como espectador impaciente, marca dónde se iría y añade interrupciones de patrón (pregunta, giro, dato, cambio visual, sonido, re-hook) calibradas al nicho.
---

# I — Inject retention

La gente se va cuando durante unos segundos no pasa nada nuevo (o cuando un comprador pierde el hilo entre demasiado ruido).

## Procedimiento

1. Lee `episodes/<ep>/script.md` como alguien haciendo scroll en el móvil.
2. Marca cada punto donde te irías y por qué.
3. Arregla cada uno con una interrupción y reescribe la tabla en el mismo formato.

## Frecuencia calibrada por nicho

- **Short entretenimiento:** una cada **5–8 s**.
- **Short B2B / venta webs o SaaS:** una cada **6–10 s**, priorizando claridad (zoom suave a prueba real, antes/después, dato concreto) sobre shakes o memes.
- **Largo:** una pequeña cada ~30 s y un re-hook grande al inicio de cada capítulo.

## Catálogo (mapeado a los skills)

| Interrupción | Ejemplo | Ejecuta |
| :-- | :-- | :-- |
| Pregunta | "¿Y por qué nadie lo notó?" | voz |
| Giro | "Pero lo raro es esto…" | voz |
| Revelación de dato / prueba | contador grande o métrica real | `video-motion-graphics` |
| Cambio visual | zoom, nuevo ángulo, demo/pantalla, corte, color | skill visual del proyecto (p. ej. `mc-blender-cinematic` o `agency-screen-demo`) |
| Golpe de sonido | whoosh, riser, impact, game-cue o corte seco de música desde `assets/sfx/` | `video-pacing-edit` |
| Re-hook | "Y aquí es donde cambia todo." | voz |

Anota la interrupción en las columnas Visual y SFX del beat. Siguiente: `script-proof`.
