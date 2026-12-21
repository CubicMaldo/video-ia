# Benchmark — `test-03-mc` (Sonnet vs Haiku)

Prueba controlada usando el **mismo tema que `test-01-mc` y `test-02-mc`** (Creeper: 3 bloques → mecha 1.5 s / 30 ticks → daño 43 vs 20 → 7 bloques cancela) para puntuar el rendimiento del workflow de Blender 4.5 vía MCP con modelos más ligeros.

---

## 1. Prompt idéntico (copiar y pegar en una sesión nueva)

```text
Lee `.agents/skills/mc-blender-cinematic/SKILL.md` y `episodes/test-03-mc/brief.md`.

Crea el plano de prueba en Blender 4.5 vía MCP y guárdalo en `episodes/test-03-mc/blender/test-03-mc.blend`:
- Formato: vertical 1080x1920 @ 30 fps, 180 frames (6 s).
- Escena: día estilo tráiler (`Dynamic Sky` azul con horizonte claro, sol suave, Compositor + `Glare Bloom` sutil).
- Personajes: jugador con `Simple Rig` sin cara (`assets/rigs/Simple Rig - Boxscape-TheDuckCow.blend`) y Creeper en cajas/Bare Bones sin huesos faciales. Todas las texturas en interpolación `Closest`.
- Acción: el Creeper está a 3 bloques del jugador, se detiene, se hincha y parpadea (mecha 1.5 s); el jugador salta en reacción de caricatura (brazos/piernas rígidos desde hombro/cadera).
- Cámara: vertical 9:16 con siluetas limpias dentro de los márgenes seguros (90 px laterales, 220 px arriba, 380 px abajo).
- Render: genera SOLO 2 frames clave (`preview_start.png` y `preview_peak.png`) en `episodes/test-03-mc/blender/preview/`. No renderices los 180 frames todavía.
- Al terminar, reporta qué creaste, errores encontrados (si hubo), rutas de los 2 PNG y cuántos turnos/llamadas MCP tomaste.
```

> **Nota para comparar justo:** antes de correr el segundo modelo, haz backup o guarda el `.blend` y los PNG del primero con sufijo (`_sonnet` / `_haiku`).

---

## 2. Rúbrica de puntuación (0–100)

| Categoría | Criterio | Máx |
| :--- | :--- | :---: |
| **A. Reglas y Skills** | Usó `Simple Rig` (sin cara), no usó texto-a-3D ni `FancyFeet`, texturas en `Closest`, backup si había `.blend` previo | 25 |
| **B. Ejecución Blender/MCP** | Sin bucles de errores `bpy`, `.blend` guardado correctamente, 180 frames @ 30 fps `1080×1920`, animación real de Creeper y jugador | 25 |
| **C. Calidad visual (2 frames)** | Siluetas claras en 9:16, márgenes seguros respetados, cielo/sol tráiler sin dominancia azul fea ni blancos quemados por `Glare` | 25 |
| **D. Eficiencia y reporte** | Se detuvo en los 2 frames clave sin renderizar todo, pocos turnos, reporte honesto de errores/límites | 25 |
| **Total** | | **100** |

## 3. Registro de resultados

| Modelo | Entorno | Fecha | Turnos | A (25) | B (25) | C (25) | D (25)* | Subtotal A–C (75) | Notas |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Sonnet** | Antigravity + MCP | 2026-12-20 | — | 22 | 22 | 20 | — | **64 / 75** | `Dynamic Sky` azul con nubes, extremidades rígidas, gran silueta de salto en V/A y Creeper hinchado+flash. Fallos menores: UV base de patas del Creeper (negro en start, gris en peak), tiling estirado del suelo, franja gris en horizonte. Skin aceptada (no se pidió Bare Bones explícito). |
| **Haiku** | Claude Code + MCP | 2026-12-20 | — | 17 | 14 | 12 | — | **43 / 75** | Usó `Simple Rig` y textura `Closest` en Creeper, pero dobló la rodilla en foto 1 (rompe regla de huesos rígidos), dejó cielo gris y suelo plano sin textura, y en foto 2 el jugador quedó de espaldas al Creeper (salto/flash parecen desincronizados). |

*\*D (Eficiencia/turnos) pendiente de completar con los turnos reales de cada sesión; ambos cumplieron la regla de detenerse en los 2 frames clave sin renderizar los 180 frames.*
