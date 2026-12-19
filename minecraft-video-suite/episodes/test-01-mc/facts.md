# Fact check — test-01-mc

Fuente principal: Minecraft Wiki (https://minecraft.wiki/w/Creeper, sección *Behavior* e infobox; https://minecraft.wiki/w/Explosion, secciones *Causes* y *Damage*). Consultado el 2026-12-18. Edición: Java Edition.

## Pasada 1 y 2 — extraer y verificar

| Afirmación en pantalla | Tipo | Seguridad | ¿Puede cambiar? | Evidencia | Veredicto |
| :-- | :-- | :-- | :-- | :-- | :-- |
| La mecha dura 1.5 s | número | alta | sí (update) | Creeper › Behavior: "explodes after 1.5 seconds (30 ticks)"; Entity data: `Fuse` por defecto 30 | CONFIRMADO |
| 30 ticks | número | alta | sí | ídem | CONFIRMADO |
| A 3 bloques se enciende | número | alta | sí | Creeper › Behavior: "When within 3 blocks of a player, a creeper stops moving, hisses, flashes and expands" | CONFIRMADO |
| A 7 bloques la mecha se cancela | número | alta | sí | Creeper › Behavior: el jugador debe alejarse 7 bloques para cancelar, "regardless of difficulty" (con línea de visión) | CONFIRMADO |
| Daño máx. 43 | número | alta | sí | Infobox Creeper: "Normal: 43HP"; Explosion › Damage: fórmula con potencia 3, distancia 0, exposición 1 → 7·3·2 + 1 = 43 | CONFIRMADO (dificultad Normal, a quemarropa) |
| Tu vida 20 | número | alta | no | Vida máxima del jugador por defecto: 20 HP (10 corazones) | CONFIRMADO |
| 1 bloque = 1 m | convención | alta | no | Un bloque mide 1 m de lado (convención del juego y de la wiki) | CONFIRMADO |
| ×6.7 más lento | cálculo propio | alta | no | 1.5 s de juego mostrados en 10.0 s de pantalla (7.0 → 17.0): 10 / 1.5 = 6.67 | CONFIRMADO |
| Distancia 6.4 → 1.5 m | puesta en escena | — | — | Valores de la escena 3D, no un dato del juego. El Creeper se detiene en 3.0 (coherente con el dato de 3 bloques); el jugador avanza hasta 1.5 | N/A (dramatización) |

## Pasada 3 — escéptico

| Línea | "Bueno, en realidad…" | Versión defendible |
| :-- | :-- | :-- |
| `DAÑO MÁX. 43` | en Difícil es más (×1.5), en Fácil menos; con armadura baja | añadir `Normal, a quemarropa` bajo el callout |
| `A 7 BLOQUES la mecha se cancela` | solo si el Creeper mantiene línea de visión; romperla también la cancela | se mantiene; añadimos `Java Edition`. La línea de visión queda para otro video |
| `a 3 bloques se enciende` | Bedrock tiene valores propios | todo el video se etiqueta `Java Edition` en la tarjeta final |
| `1.5 SEGUNDOS` | un Creeper cargado tiene la misma mecha pero más potencia (6) | el hook habla de la mecha, que es igual; no se afirma nada del cargado |

## Checklist script-proof

- [x] Hook funciona como texto sin sonido (`1.5 SEGUNDOS / antes de que explote`).
- [x] Palabras: 0 habladas; ~36 en pantalla, ≤ 5 por golpe.
- [x] Ninguna línea pasa de un respiro.
- [x] Cada número del texto en pantalla está en esta tabla.
- [x] Afirmaciones en presente válidas a 2026-12-18 (wiki actual).
- [x] CTA de una línea: `A 7 BLOQUES / la mecha se cancela`.
- [x] Humanizer: texto en pantalla sin contrastes "no es X, es Y", sin cierres de moraleja ni hype.
