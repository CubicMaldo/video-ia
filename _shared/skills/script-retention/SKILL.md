---
name: script-retention
description: Paso I del método SCRIPT. Lee el guion como espectador impaciente, marca dónde se iría y añade interrupciones de patrón (pregunta, giro, dato, cambio visual, sonido, re-hook) calibradas al nicho.
---

# I — Inject retention

La gente se va cuando durante unos segundos no pasa nada nuevo (o cuando un comprador pierde el hilo entre demasiado ruido).

## Procedimiento

1. Lee `episodes/<ep>/script.md` como alguien haciendo scroll en el móvil bajo las **3 decisiones del espectador (*Stop · Stay · Act*)**: ¿qué lo frena en `0–2 s` (*Stop*), qué lo sostiene sin caer en el medio (*Stay*) y qué le da una razón clara para guardar, compartir o actuar al final (*Act*)?
2. **Test de cadena de bucles abiertos:** revisa fila por fila qué pregunta **cierra** cada beat y qué pregunta nueva **abre** (excepto el payoff final). Si un tramo solo informa sin dejar una duda viva —en *story*: causa → consecuencia; en B2B: problema → prueba → resultado—, es punto de fuga. *(Fuente: Seo Brothers `@seo.bros`, https://www.instagram.com/reel/Dgv6I7KR4gw/, 2026-12-10.)*
3. Marca cada punto donde te irías y por qué.
4. Arregla cada uno con una interrupción y reescribe la tabla en el mismo formato.

## Frecuencia calibrada por nicho

- **Short entretenimiento (YouTube Shorts / TikTok / Reels):** una cada **3–5 s** (cortes en golpes de audio o cambios de palabra; en momentos contemplativos puede respirar hasta 6–8 s).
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
| Voz en 2 roles *(educativo / B2B)* | alternar *experto* + *escéptico* que pregunta la duda literal del espectador ("¿y por qué pasó eso?", "dame un ejemplo") | voz |
| Hilo visual recurrente *(listas, tutoriales o `mc-explainer`)* | contador o barra de progreso discreta que avanza hasta el final (no forzar en comedia narrativa pura) | `video-motion-graphics` |

Anota la interrupción en las columnas Visual y SFX del beat. Siguiente: `script-proof`.
