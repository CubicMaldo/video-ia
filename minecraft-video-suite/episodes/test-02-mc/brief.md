# Brief del Episodio — test-02-mc (recreación de test-01-mc)

- **Título provisional:** Tienes 1.5 segundos (y basta con correr)
- **Nicho / canal:** Minecraft faceless, ensayo técnico corto con lenguaje tráiler (3D de rig plano + HUDs Polish v3).
- **Audiencia:** jugadores de Java Edition que conocen al Creeper pero no sus números (rango de mecha, ticks, distancia de cancelación). Ven en el móvil, muchas veces sin sonido.
- **Trabajo del video:** tensión + un dato que salva partidas: si corres a 7 bloques, la mecha se cancela.
- **Plataforma:** Shorts / Reels / TikTok. Vertical `1080×1920 @ 30 fps`.
- **Duración y palabras:** ~27 s. Sin voz en off. Texto en pantalla ≤ 5 palabras por golpe, ~30 palabras en total.
- **Objetivo:** guardados y comentarios ("yo me quedaba quieto").
- **Tono:** tenso → cómico → resolutivo. Cero hype.
- **Tema (una idea):** la misma escena dos veces. Toma 1: el jugador se congela y la mecha llega a 0. Toma 2 (rebobinado): corre, cruza los 7 bloques y la mecha se cancela.
- **Idioma:** español (fuente Minecraft: sin `é` ni mayúsculas acentuadas; `Daño` en caja mixta).
- **CTA (una línea):** tarjeta final `Huye a 7 bloques`.
- **Repetibilidad:** formato "Toma 1 falla / Toma 2 acierta" para cualquier mob o mecánica, con el mismo set y los mismos 5 HUDs.

## Qué cambia respecto a test-01-mc

| test-01-mc (piloto) | test-02-mc |
| :-- | :-- |
| `Player FancyFeet` (cara articulada) | `Simple Player` de `assets/rigs/Simple Rig - Boxscape-TheDuckCow.blend`, solo FK en hombro/cadera, sin cara |
| Creeper con rig MCPrep (cejas, boca, ojos) | Creeper modelado con cajas del modelo Java (cabeza 8³, cuerpo 8×12×4, 4 patas 4×6×4) + textura Bare Bones, sin huesos faciales |
| Noche gris, niebla, texturas vanilla | Día tráiler: Bare Bones `Closest`, Dynamic Sky azul con horizonte claro, sol suave, Compositor + `Glare Bloom` |
| 3 planos, cámara casi fija, 11 s de freeze | 6 planos + rebobinado, ninguno pasa de 5 s; acción en cada plano |
| HUD tipo dashboard (placas `#0E1113`, JetBrains Mono) | 5 plantillas Polish v3 adaptadas a 9:16 |
| Final pasivo ("A 7 bloques se cancela" sobre freeze) | Se ve: el jugador cruza el anillo de 7 bloques y el Creeper se desinfla |

## Plantillas HUD elegidas (copiadas y adaptadas en `motion/`)

| Plantilla | Uso en test-02 | Por qué |
| :-- | :-- | :-- |
| `d1-location-title` | Hook `1.5 SEGUNDOS` y separador `OTRA VEZ` | Título sin caja, se lee en < 1 s |
| `d2-player-nametag-callout` | Flecha sobre el Creeper `3 BLOQUES` (toma 1) y sobre el anillo `7 BLOQUES` (toma 2) | Señala el dato en el 3D en vez de explicarlo |
| `c4-progress-xp-bar` | Barra de mecha `1.50 s → 0.00 s` (toma 1) y `→ CANCELADA` (toma 2) | Es literalmente una cuenta atrás; reemplaza el HUD dashboard del piloto |
| `c1-mob-vs-mob-clash` | `43 Daño` vs `20 Vida` sobre el freeze de la explosión | El choque numérico es el castigo de la toma 1 |
| `a4-mob-stats-polaroid` | Tarjeta de cierre: `Mecha 30 ticks · Daño 43 · Huye a 7 bloques` | Resumen guardable = CTA |

**Descartadas:** `a1` (showcase de ítem 16:9, redundante con `a4`), `a2`/`c3` (el contador ya vive en `c4`), `a3` (arma), `a5` (render de jugador: el jugador ya está en el 3D), `b1`/`b2` (crafteo/loot), `c2` (tier list), `c5` (toggle de regla), `d3` (mapa), `d4` (lista de objetivos), `d5` (calendario). Ninguna aporta al tema.

## Look y tokens

| Token | Valor | Origen |
| :-- | :-- | :-- |
| Display | `minecrafter` (números y titulares ≥ 64 px, sombra dura) | `assets/hud-templates/README.md` |
| Etiquetas | `Minecraft` Bold/Regular (caja mixta) | ídem |
| Acento peligro | `#FF3B3B` | Paleta Danger/Alert, `mc-animation-patterns.md` §1 |
| Acento Creeper | `#62BC4A` (verde del `creeper.png` de Bare Bones) | textura real |
| Blanco MC | `#FFFFFF` con sombra `#1B1B1B` | §1 |
| Seguridad | `#45F3FF` solo para `CANCELADA` / anillo de 7 bloques | Paleta Deep Dark §1 |

Márgenes seguros 9:16: 90 px laterales, 220 px arriba, 380 px abajo.
