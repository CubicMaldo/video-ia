# Brief del Episodio — test-03-mc (benchmark de modelo ligero)

- **Título provisional:** Tienes 1.5 segundos (y basta con correr)
- **Propósito:** Benchmark controlado del workflow 3D en **Blender 4.5 vía MCP** con modelos ligeros (p. ej. **Sonnet** vs **Haiku**) usando el mismo tema que `test-01-mc` y `test-02-mc`.
- **Plataforma y formato:** Shorts / Reels / TikTok · Vertical `1080×1920 @ 30 fps`.
- **Duración de esta prueba (slice medible):** ~6 s (180 frames) — 1 plano principal con acción completa para poder puntuar rápido sin quemar renders largos.
- **Idioma:** español (sin voz en off).
- **Tema (mismo de `test-01-mc` y `test-02-mc`):** el Creeper enciende su mecha a **3 bloques** (1.5 s / 30 ticks). Si el jugador se congela, recibe **43 de daño** (vs 20 de vida); si corre a **7 bloques**, la mecha se cancela. Datos verificados en [facts.md](facts.md).

## Estándar técnico obligatorio (`mc-blender-cinematic`)

1. **Backup antes de mutar:** si existe un `.blend` previo en `blender/`, correr `tools/backup-scene.ps1`.
2. **Rigs y mallas permitidas:**
   - Jugador con **rig plano sin cara** (`assets/rigs/Simple Rig - Boxscape-TheDuckCow.blend`, solo FK hombro/cadera, sin doblar huesos `Lower`).
   - Creeper con cajas del modelo Java o textura Bare Bones sin huesos faciales.
   - **Prohibido:** texto-a-3D, `Player FancyFeet`, caras articuladas.
3. **Materiales y luz estilo tráiler:**
   - Texturas con interpolación **`Closest`** (pixel-art nítido, sin blur).
   - Día tráiler: `Dynamic Sky` (azul con horizonte claro) y sol con ángulo suave.
   - Compositor con `Use Nodes` + `Glare` en modo `Bloom` (sin quemar blancos).
4. **Cámara y render de prueba:**
   - Vertical `1080×1920 @ 30 fps`, lectura clara de silueta del Creeper y jugador.
   - Renderizar **2 frames clave** (`preview_start.png`, `preview_peak.png`) en `blender/preview/` **antes** de lanzar secuencia completa.
   - **NO** renderizar la secuencia completa de 180 frames hasta que los 2 frames clave pasen revisión.

## Look y tokens (referencia `test-02-mc`)

- Acento peligro: `#FF3B3B`
- Acento Creeper: `#62BC4A`
- Blanco MC: `#FFFFFF` (sombra `#1B1B1B`)
- Seguridad / 7 bloques: `#45F3FF`
- Márgenes seguros 9:16: 90 px laterales, 220 px arriba, 380 px abajo.
