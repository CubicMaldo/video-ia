---
name: mc-style-speedsilver
description: Dirección creativa, pacing y lenguaje visual inspirado en SpeedSilver para videos faceless de Minecraft (sin copiar su formato de 100 jugadores). Activar antes de diseñar HUDs, elegir paleta/tipografía, escribir guiones visuales o evaluar retención.
---

# Estilo y Dirección Creativa (Referencia SpeedSilver)

## Gate obligatorio antes de fijar estética (Anti-Slop)

Revisa `references/` **antes** de definir paleta cromática, fuentes definitivas, diseño de HUDs o curvas de animación.
- Si `references/` no tiene al menos 2–3 capturas reales y timestamps concretos (hook, HUD/mapa y toma 3D), **detente y pídelos al usuario** en lugar de inventar tokens visuales.
- Nunca uses por defecto gradientes violetas, bordes con glow, ni `Inter` / `Geist` sin justificación de referencia.

## Qué SÍ replicamos (lenguaje, no formato)

1. **Hook y escala (0–30 s):**
   - Plantea la pregunta, misterio o apuesta desde la primera frase; cero intros de logo ni "hola gente".
   - Cambios visuales rápidos al inicio (referencia inicial orientativa: cada 2–4 s, ajustar tras medir referencias reales en `references/`).
2. **Pacing narrativo:**
   - Cero aire muerto (*dead air*). Todo silencio sin intención dramática/cómica se poda.
   - Escalada progresiva: simple al inicio, más capas visuales y tensión conforme avanza la historia.
3. **Motion graphics legibles y con carácter:**
   - HUDs de estado, contadores, mapas/zonas, barras de progreso, líneas de tiempo y tipografía cinética breve (máx. ~5 palabras por golpe visual).
   - Espaciado uniforme ($X = X$) y jerarquía clara entre dato principal y etiqueta secundaria.
4. **3D estilo tráiler de Minecraft (simple y expresivo por movimiento):**
   - Personajes con **rigs planos** (`Simple Rig`, sin extremidades hiper-articuladas ni caras en malla): la emoción se comunica con **poses y movimiento corporal tipo caricatura**, reforzada con expresiones 2D planas en textura con `face()`.
   - Entornos limpios (referencia: texturas **Bare Bones**), cielo **Dynamic Sky** azul tipo tráiler con horizonte claro, sombras suaves/aplanadas, `Color Balance` limpio y `Glare` en modo `Bloom` controlado (ver [mc-blender-cinematic](../mc-blender-cinematic/SKILL.md)).
   - *Nota:* el estilo exacto de iluminación varía por escena; esta guía orienta el lenguaje base, no fija un preset rígido.
5. **Cadencia variable por emoción y cuerpo rígido (*Into the Spider-Verse*, *The Lego Movie*, *The Lego Batman Movie*):**
   - El personaje se mueve por poses sostenidas y rígidas (sin *squash & stretch* orgánico), con arcos fluidos; su número de poses por segundo cambia con lo que siente. La cámara sigue continua y la velocidad rápida usa *brick blur* / *replacement*.
   - Leer [cadencia-variable.md](../../../references/cadencia-variable.md) antes de animar personajes, mobs o sprites protagonistas.
6. **Sound design como columna vertebral:**
   - Cada aparición de UI, transición o cambio de escena lleva cue de SFX (`whoosh`, `riser`, `impact`, click).
   - La música baja bajo la voz y se corta en seco en pausas dramáticas o cómicas.

## Qué NO replicamos

- Eventos de 100 jugadores ni mecánicas que dependan de comunidad previa.
- Guiones, miniaturas literales, frases firma o branding de `@SpeedSilver`.

## Tokens pendientes de llenar con referencias reales

Una vez existan capturas en `references/`, completa esta sección con evidencia medida:
- **Paleta (`bg`, `fg`, `accent`, `muted`, `danger`):** `PENDIENTE`
- **Tipografía (Display + HUD/tabular OFL):** `PENDIENTE`
- **Curvas bézier / duración de pops:** `PENDIENTE`
- **Cadencia medida (segundos por plano en hook / desarrollo / clímax):** `PENDIENTE`
