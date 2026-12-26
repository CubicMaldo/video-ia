---
name: script-method
description: Orquestador universal del método SCRIPT (Set, Craft, Run, Inject, Polish, Test) para escribir guiones de video que retienen y son verificables en cualquier canal (Minecraft, agencia web, SaaS u otros nichos). Activar al empezar un episodio nuevo o cuando pidan "escribe el guion" antes de editar o renderizar.
---

# Método SCRIPT (orquestador universal)

Pipeline obligatorio, en orden. Cada paso tiene su skill; no saltes pasos ni mezcles.

| Paso | Skill | Salida |
| :-- | :-- | :-- |
| S | `script-brief` | `episodes/<ep>/brief.md` completo |
| C | `script-hooks` | 10 hooks, top 3, hook elegido en `brief.md` |
| R | `script-structure` | `episodes/<ep>/script.md` (tabla de beats) |
| I | `script-retention` | `script.md` con interrupciones de patrón |
| P | `script-proof` | `script.md` pulido + `episodes/<ep>/facts.md` |
| T | `script-track` | 3 reglas nuevas para el siguiente `brief.md` |

## Reglas globales

- Antes del paso S, el **skill de estilo propio del proyecto** (p. ej. `mc-style-speedsilver` en Minecraft o `agency-style-sales` en webs/SaaS) manda sobre tono, audiencia y lenguaje visual. Si `references/` no tiene material, pídelo.
- El guion es el plan de edición: la columna Visual alimenta las herramientas del proyecto (Blender, demos de pantalla, cámara) + `video-motion-graphics`; Voz y SFX alimentan `video-pacing-edit`.
- Audio primero: el conteo de palabras fija la duración real.
- Si algo del brief es ambiguo, haz **máximo 3 preguntas cortas** antes de escribir.
- Para prosa que suene artificial o IA, aplica siempre `humanizer`.
- El guion es una parte de la primera entrega: junto con la voz guía y el storyboard escrito, y ahí se espera la aprobación (`_shared/WORKFLOW.md`).
- Termina siempre con `video-jury` sobre el `.mp4` exportado, no sobre el guion.
