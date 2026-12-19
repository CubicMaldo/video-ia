---
name: script-structure
description: Paso R del método SCRIPT. Construye episodes/<ep>/script.md sobre estructura probada según formato (Short / largo) y objetivo (entretenimiento, educación, venta web/SaaS) en la tabla de beats del proyecto.
---

# R — Run the structure

## Estructuras por duración

- **Short (15–90 s):** Hook 2–3 s · Setup ~15 % · Tensión/Prueba ~30 % · Payoff ~40 % · CTA últimos 3–5 s.
- **Largo (5 min+):** Hook en 30 s mostrando el payoff · Promesa · 3–5 capítulos (cada uno con re-hook) · CTA medio (suscripción o recurso) · Payoff · Outro hacia el siguiente video.

## Adaptación por trabajo del video

- **Entretener / Lore:** conflicto → contexto mínimo → escalada *"pero / entonces"* → giro → payoff.
- **Enseñar / Técnico:** mito o duda → demo rápida → explicación por capas → prueba → conclusión accionable.
- **Vender webs / SaaS / B2B:** evidencia del problema real → diagnóstico sobrio (qué cuesta) → solución + prueba en pantalla (antes/después o demo real) → cómo funciona (máx. 3 pasos) → CTA único y honesto.

## Salida: `episodes/<ep>/script.md`

Una fila por beat (~2–4 s en hook, ~4–6 s en desarrollo; más respirado en demos B2B que requieran lectura):

`# | Tiempo est. | Visual (3D / Cámara / Screen Demo / EffectCraft / FigCraft) | Voz / Narración | SFX / Música`

- Voz: frases cortas, palabras simples, como se habla. Jerga solo si se explica en la misma línea.
- Visual: concreto y producible (qué escena, qué pantalla, qué HUD/overlay). Sin "algo épico".
- Suma de palabras de Voz dentro de ±10 % del objetivo del brief.
- La tabla es el plan de edición: no dejes la columna Visual vacía.

Siguiente: `script-retention`.
