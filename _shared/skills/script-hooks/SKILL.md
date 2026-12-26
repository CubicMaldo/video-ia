---
name: script-hooks
description: Paso C del método SCRIPT. Genera 10 hooks (<12 palabras, 6 estilos distintos), rankea top 3 y elige uno que también funcione como texto en pantalla. Universal para entretenimiento, educación y venta B2B/SaaS.
---

# C — Craft hooks

Los primeros **0–1 s** (y como máximo 2–3 s en video largo) deciden la retención. **El hook le gana al estilo.** Nunca aceptes el primer hook.

## Procedimiento

1. Lee `episodes/<ep>/brief.md` y el skill de estilo del proyecto.
2. Escribe **10 hooks**: <12 palabras, fáciles de decir en voz alta, cada uno con estilo distinto, sin clickbait que el video no pueda cumplir. Descarta los clichés genéricos de IA y aplica la **prueba de ampliación**: que alguien fuera del núcleo *hardcore* también entienda por qué quedarse (nostalgia, misterio, contraste o problema humano).
3. Marca el **top 3** con una línea de por qué frena el scroll (en B2B/venta: por qué genera confianza inmediata).
4. Elige uno y escríbelo en `brief.md` (campo Hook). Debe pasar el **test sin sonido en el frame 0–1 s**: antes de la primera palabra ya debe verse algo raro o el conflicto (si el inicio es lento, abre con el momento más llamativo y explícalo después). Si el formato usa texto en pantalla, debe leerse de golpe.

## Estilos

| Estilo | Fórmula |
| :-- | :-- |
| Contraste | gran brecha antes/después |
| Número de choque | dato inesperado y verificable al frente |
| Error | "Lo estás haciendo mal…" / "Esto cuesta clientes…" |
| Secreto | algo oculto o ignorado |
| Promesa | qué obtienen y en cuánto tiempo |
| Bucle abierto | empieza la historia o auditoría, retiene el final |

## Reglas de rigor

- Todo dato en el hook (métricas, fechas, precios, versiones, resultados) se verifica en `script-proof`.
- Si pide "garantizado / siempre / imposible / 10x asegurado", reescribe a algo demostrable en cámara.
- **Para nichos específicos:** aplica las fuentes oficiales del proyecto (p. ej. en Minecraft: wiki oficial / changelog de Mojang; en agencia/SaaS: capturas reales, analytics o casos demostrables).

Siguiente: `script-structure`.
