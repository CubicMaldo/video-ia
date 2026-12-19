# Brief del Episodio — test-01-mc (piloto)

- **Título provisional:** 1.5 segundos antes de que explote un Creeper
- **Nicho / canal:** Minecraft faceless, ensayo técnico corto con lenguaje SpeedSilver (HUDs, datos, 3D cinemático).
- **Audiencia:** jugadores de Java Edition que conocen al Creeper pero no sus números exactos (rango de mecha, ticks, daño). Ven en el móvil, muchas veces sin sonido.
- **Trabajo del video:** entretener con tensión + enseñar un dato útil.
- **Plataforma:** Shorts / Reels / TikTok. Vertical 1080x1920 @ 30 fps.
- **Duración y palabras:** 28 s. Sin voz en off: 0 palabras habladas. Texto en pantalla ≤ 5 palabras por golpe visual, ~35 palabras en total.
- **Objetivo:** guardados y comentarios ("yo siempre corro tarde").
- **Tono:** tenso, preciso, seco. Cero hype.
- **Tema (una idea):** la mecha del Creeper dura 1.5 s y se enciende a 3 bloques; aquí se ve en cámara lenta.
- **Debe incluir:** distancia en bloques (6.4 m → 1.5 m), contador de mecha (1.50 s → 0.00 s), 1 callout con dato verificado, tarjeta de cierre con el dato de supervivencia (7 bloques).
- **CTA (una línea):** la tarjeta de cierre es el CTA implícito: "A 7 bloques la mecha se cancela".
- **Idioma:** español.
- **Repetibilidad:** formato "N segundos antes de…" aplicable a otros mobs/mecánicas con el mismo set voxel y los mismos HUDs.
- **Hook:** `1.5 SEGUNDOS` / `antes de que explote` (ver hooks abajo).
- **Cierre / Payoff:** freeze-frame en el impacto (0.00 s) → daño máx. 43 vs 20 de vida → tarjeta "A 7 bloques la mecha se cancela".
- **Escenas 3D necesarias (Blender):**
  1. Plano A (0–4 s): contrapicado, jugador frente al Creeper, key direccional cálida + rim fría + niebla volumétrica sutil.
  2. Plano B (4–15 s): dolly-in lento con DOF sobre el Creeper; el Creeper llega a 3 bloques y se detiene; el jugador da un paso hacia él.
  3. Plano C (15–17 s): cambio de ángulo con retroceso rápido de cámara, pose de reacción del jugador, Creeper hinchado y en blanco en el frame de impacto.
- **Motion graphics necesarios (FigCraft / EffectCraft):**
  1. Hook title (0–3 s).
  2. HUD táctico: distancia + mecha en JetBrains Mono tabular.
  3. Callout con línea conectora al Creeper + callout de daño + tarjeta de cierre.
- **Referencias específicas:** `references/` todavía vacío. Los tokens de abajo los fijó el usuario para este piloto; no son plantillas definitivas de `mc-style-speedsilver`.

## Tokens (piloto)

| Token | Valor | Uso |
| :-- | :-- | :-- |
| Display | Barlow Condensed ExtraBold / Bold (`assets/fonts/`) | títulos, etiquetas |
| Tabular | JetBrains Mono (`assets/fonts/JetBrainsMono-VF.ttf`) | cifras de distancia y mecha |
| `bg` | `#0E1113` | placas del HUD, tarjeta de cierre |
| `fg` | `#F2F1EC` | todo el texto |
| `accent` | `#FF5A1F` | cifras críticas, línea del callout, barra de mecha |

Sin gradientes, sin glows. Márgenes seguros 9:16: 90 px laterales, 220 px arriba, 380 px abajo (zona de UI de Shorts).

Palabras objetivo: 0 habladas; ~35 en pantalla (±10 %).

## Hooks (script-hooks)

| # | Estilo | Hook (<12 palabras) |
| :- | :-- | :-- |
| 1 | Número de choque | 1.5 segundos antes de que explote. |
| 2 | Contraste | A 3 bloques: paseo. A 2.9: cuenta atrás. |
| 3 | Error | Si oyes el siseo, ya vas tarde. |
| 4 | Secreto | Si te pierde de vista, el Creeper no explota. |
| 5 | Promesa | En 25 segundos sabrás cuándo correr de un Creeper. |
| 6 | Bucle abierto | Esto pasa en los últimos 30 ticks. |
| 7 | Número de choque | 43 de daño. Tú tienes 20 de vida. |
| 8 | Contraste | 30 ticks separan un paseo de una pantalla de muerte. |
| 9 | Error | Dar un paso más fue su error. |
| 10 | Bucle abierto | Él no sabe que la mecha ya está encendida. |

Top 3:
1. **#1** — una cifra + amenaza conocida; se lee en < 1 s sin audio y es la misma cifra que arranca el contador.
2. **#7** — choque numérico fuerte, pero gasta el payoff en el segundo 0.
3. **#10** — bucle abierto potente, pero pide leer una frase larga sobre 3D en movimiento.

**Elegido: #1.** En pantalla: `1.5 SEGUNDOS` (grande, "1.5" en acento) + `antes de que explote` (secundaria).
