---
name: script-track
description: Paso T del método SCRIPT. Analiza hooks y métricas de los últimos videos (vistas 3 s, retención media, caídas, compartidos, comentarios, conversiones/CTA) y devuelve 3 reglas para el siguiente brief, manteniendo hooks-swipe.md y retention-tracker.csv.
---

# T — Test & track

## Diagnóstico

| Métrica | Dice | Acción |
| :-- | :-- | :-- |
| Vistas en los primeros 3 s / retención 30 s | si el hook funciona | probar otro estilo de hook |
| CTR (título + miniatura / primer frame) | si la promesa genera clic | cambiar ángulo o contraste visual |
| Retención media (AVD) | si el medio aguanta | más interrupciones o mejor estructura |
| Punto de caída | el momento aburrido o confuso exacto | cortar, acelerar o aclarar |
| Compartidos / guardados | si vale la pena pasarlo | payoffs o pruebas más útiles/sorprendentes |
| Comentarios | si el tema o CTA aterriza | pregunta más simple y concreta |
| Clics / leads / demos *(canales comerciales)* | si genera confianza real | reforzar prueba visual y simplificar CTA |

## Procedimiento

1. Pide al usuario (no inventes cifras) los últimos N videos: hook, vistas, CTR, retención 30 s, retención media, compartidos, punto de caída y (si es canal comercial) clics/leads.
2. Actualiza `episodes/retention-tracker.csv` (plantilla en `_shared/templates/retention-tracker.csv`).
3. Busca patrones en los que mejor rindieron.
4. Escribe **3 reglas** nuevas y añádelas a `references/` o al `brief.md` del siguiente episodio (respetando **1 estilo × 10 videos** antes de cambiar la estética base).
5. Guarda los hooks ganadores en `references/hooks-swipe.md` (una línea: hook · estilo · métrica). Con ~10 videos úsalos como ejemplos en `script-hooks`.
