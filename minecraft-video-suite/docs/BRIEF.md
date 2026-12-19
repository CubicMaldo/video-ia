# Brief del Proyecto — Minecraft Video Suite

## Objetivo

Construir una **suite modular de producción** (MCPs + Skills + Hooks, sin harness propio) para crear videos *faceless* de Minecraft donde **la IA ejecute la mayor parte del trabajo pesado** (guion, cortes de ritmo, motion graphics, armado base en Blender, QA) y el criterio humano se concentre en el ángulo, el hook y el pulido final.

## Qué se toma como inspiración (y qué NO)

- **Sí se toma de SpeedSilver (`@SpeedSilver`):**
  - Pacing agresivo con cero tiempo muerto (*dead air*), J/L cuts y *speed-ramping* al impacto.
  - Motion graphics limpios: HUDs de estado, contadores, mapas/territorios, barras de progreso y tipografía cinética con *easing* real.
  - Cinemáticas 3D en **Blender** integradas con el flujo narrativo (no video generado por IA que deforme bloques).
  - *Sound design* preciso: `whoosh`, `riser`, `impact` y cortes de música para comedia o tensión.
- **No se copia:**
  - Su **formato** (eventos masivos de 100 jugadores), porque exige una audiencia y comunidad que todavía no existe.
  - Guiones, branding, intros ni assets específicos del creador.

## Formatos objetivo (funcionan desde 0 audiencia)

1. **Mini-documentales / historia / lore (8–15 min):** historias de servidores, mitos, origen de mods o exploits, icebergs. Alta automatización (~80%).
2. **Ensayos técnicos / "Por qué X funciona así" (6–12 min):** mecánicas ocultas, optimización, generación de mundo, redstone, IA de mobs. Alta automatización (~85%) y fuerte uso de motion graphics paramétricos.
3. **Shorts de prueba / validación (45–60 s):** ideal para validar estilo, voz, HUDs y pacing antes de escalar a episodios largos (~85–90%).

## Filosofía técnica

- **Por qué NO un harness (`studio-motor-video` / `Artcraft/studio.py`):** mantener un orquestador o motor de escenas propio desvía tiempo de hacer buenos videos y limita el acabado visual frente a software real.
- **Por qué NO Adobe pirateado:** versiones congeladas, sin MCP nativo fiable, mantenimiento frágil con scripts `.jsx` viejos, y riesgo innecesario de seguridad/licencia si el canal crece.
- **Stack elegido:**
  - **Blender 4.5** + `mcp-for-blender` (3D real de Minecraft).
  - **ArtCraft** (`EffectCraft`, `FigCraft`, `FilmCraft`) vía sus CLIs MCP nativos.
  - **FFmpeg / FFprobe** + scripts PowerShell ligeros (QA, backups, chequeo de entorno).
  - **Opcional local:** transcripción/TTS con las herramientas ya presentes en la PC (`FunAudioLLM` o `studio-audio`), solo como CLI externa cuando haga falta.

## Qué queda por decidir (Cero suposiciones)

- [x] **Primer formato piloto:** Short de **40 s** sobre una curiosidad de Minecraft (`episodes/ep01-short/`).
- [ ] **Referencias reales en `references/`:** 2–3 capturas/timestamps de SpeedSilver (un hook, un HUD/mapa, una toma 3D) para aterrizar `mc-style-speedsilver`.
- **Idioma / voz del canal:** flexible (**español o inglés**, sin bloquear uno todavía). Transcripción local reutilizando `studio-audio` vía `tools/transcribe.ps1` (cero gasto extra de tokens en ASR).
- **Estrategia SFX:** priorizar impacto y reconocimiento en edición — además de UI/whooshes/risers/impacts, usar `assets/sfx/game-cues/` para sonidos icónicos de otros videojuegos (p. ej. baja/kill de Apex Legends). *(Nota: revisar licencias si el canal escala a monetización/reclamos en YouTube.)*
- [ ] **Plan B de NLE:** evaluar **DaVinci Resolve (gratis)** solo si en la prueba piloto `FilmCraft` se queda corto en *speed-ramping*, color o mezcla de audio.
