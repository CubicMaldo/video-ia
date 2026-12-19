# Guion y Plan Visual — test-01-mc

Vertical 1080x1920 @ 30 fps · 28.0 s · sin voz en off. La columna "Texto en pantalla" sustituye a Voz.
Escala temporal: la mecha real (1.5 s) se estira entre 7.0 s y 17.0 s de pantalla (×6.7 más lento).

## Pasada de retención (script-retention)

Lectura como scroller impaciente sobre el primer borrador (3 beats largos de 4/11/13 s):

| Punto | Por qué me iría | Arreglo |
| :-- | :-- | :-- |
| 4–7 s | dolly lento sin nada nuevo tras el título | distancia baja en vivo + tick por cada metro |
| 7–10 s | el contador corre pero nada cambia | etiqueta "MECHA ACTIVA" con hiss + paso del jugador en 9 s |
| 12–15 s | el callout se queda quieto | punch-in de cámara + flash blanco del Creeper en 13.0 s |
| 17–28 s | 11 s de freeze serían aire muerto | freeze de 5 s con callout de daño + micro-drift, luego tarjeta de cierre con su propio golpe |

Interrupciones finales (máx. 3.5 s entre una y otra): 0.0 · 3.0 · 4.0 · 7.0 · 9.0 · 10.5 · 13.0 · 15.0 · 17.0 · 19.5 · 22.0 · 25.5.

## Beats

| # | Tiempo | Visual (Blender / FigCraft / EffectCraft) | Texto en pantalla | SFX |
| :- | :-- | :-- | :-- | :-- |
| 1 | 0.0–3.0 | **Plano A** (Blender): contrapicado a ras de hierba, jugador de espaldas en primer término, Creeper a 6.4 bloques, niebla fría al fondo. Travelling lateral corto. Hook title entra con ease-out + motion blur (EffectCraft). | `1.5 SEGUNDOS` / `antes de que explote` | `whooshes/` corto al 0.0 |
| 2 | 3.0–4.0 | Plano A sigue; el título sale hacia arriba, entra la placa HUD (bloque inferior). | `DISTANCIA 6.4 m` | `ui/` click al 3.0 |
| 3 | 4.0–7.0 | **Plano B** (Blender): dolly-in lento sobre el hombro del jugador, DOF con foco en el Creeper, que camina de 6.4 a 3.0 bloques y se detiene. | Distancia `6.4 → 3.0 m` · `1 bloque = 1 m` | `whooshes/` al 4.0 (corte A→B) · tick `ui/` por cada metro |
| 4 | 7.0–9.0 | Plano B: el Creeper se detiene y empieza a hincharse levemente. Etiqueta de estado cambia a acento. | `MECHA ACTIVA` · mecha `1.50 s` · `a 3 bloques se enciende` | hiss de mecha (earshot) al 7.0 · `risers/` arranca 7.0→17.0 |
| 5 | 9.0–10.5 | Plano B: el jugador da un paso hacia el Creeper (3.0 → 1.5 bloques). | Distancia `3.0 → 1.5 m` · `×6.7 más lento` | tick `ui/` en 9.0 |
| 6 | 10.5–13.0 | Plano B: dolly continúa; callout con línea conectora sale del Creeper. | `MECHA: 30 TICKS` | `ui/` pop al 10.5 |
| 7 | 13.0–15.0 | Plano B: punch-in de cámara; el Creeper parpadea en blanco. Micro-drift en el callout. | mecha `≈0.30 s` | tick + golpe seco al 13.0 |
| 8 | 15.0–17.0 | **Plano C** (Blender): cambio de ángulo 90°, retroceso rápido de cámara, jugador en pose de reacción, Creeper hinchado y blanco. | mecha `0.30 → 0.00 s` | `whooshes/` al 15.0 · riser al máximo |
| 9 | 17.0–22.0 | Frame de impacto congelado (freeze-frame en FilmCraft) + flash de 2 frames + desaturación ligera y empuje lento (micro-drift). Callout de daño. | `0.00 s` · `DAÑO MÁX. 43` / `TU VIDA 20` · `Normal, a quemarropa` | `impacts/` al 17.0 · corte seco del riser · `ui/` click al 19.5 |
| 10 | 22.0–28.0 | Tarjeta de cierre sobre el freeze oscurecido (`bg` al 85 %). Entrada con ease-out, hold con micro-drift. | `A 7 BLOQUES` / `la mecha se cancela` · `Java Edition` | `whooshes/` suave al 22.0 · `ui/` tick final al 25.5 |

Texto total en pantalla: ~36 palabras.
