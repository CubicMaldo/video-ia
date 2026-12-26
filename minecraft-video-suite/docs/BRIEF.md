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
3. **Shorts de prueba / validación (lo que pida la historia, sin relleno):** ideal para validar formato repetible, voz propia, HUDs y pacing antes de escalar a episodios largos (~85–90%).
   - **Criterio de monetización (YPP vigente desde 2027-02-01, fuente oficial `blog.youtube` consultada 2026-12-21):** para nuevos canales, el acceso a anuncios exige 1 000 subs + 8 000 h de video largo (365 d) o 20 M de vistas en Shorts (90 d); además, cobrar anuncios en Shorts exige mantener un piso recurrente de 10 M de vistas cada 90 días (si baja, se pausa el pago de Shorts, no el de largos). Por eso los Shorts validan idea y atraen audiencia, pero **el puente a videos largos (8–15 min) es la vía estable de monetización**.

## Filosofía técnica

- **Por qué NO un harness (`studio-motor-video` / `Artcraft/studio.py`):** mantener un orquestador o motor de escenas propio desvía tiempo de hacer buenos videos y limita el acabado visual frente a software real.
- **Por qué NO Adobe pirateado:** versiones congeladas, sin MCP nativo fiable, mantenimiento frágil con scripts `.jsx` viejos, y riesgo innecesario de seguridad/licencia si el canal crece.
- **Stack elegido:**
  - **Blender 4.5** + `mcp-for-blender` (3D real de Minecraft).
  - **ArtCraft** (`EffectCraft`, `FigCraft`, `FilmCraft`) vía sus CLIs MCP nativos.
  - **FFmpeg / FFprobe** + scripts PowerShell ligeros (QA, backups, chequeo de entorno).
  - **Opcional local:** transcripción/TTS con las herramientas ya presentes en la PC (`FunAudioLLM` o `studio-audio`), solo como CLI externa cuando haga falta.

## Decisiones y pendientes

- [x] **Formato actual:** Shorts de comedia animados en Blender, con Steve de protagonista (`episodes/test-1.0-mc`, `ep02`, `ep03`, `ep04-sift`).
- [x] **Referencias reales:** en `references/`, con índice en su README.
- [x] **Idioma y voz:** español latino, humor seco, la misma voz en todos los episodios.
- **Estrategia SFX:** priorizar impacto y reconocimiento en edición — además de UI/whooshes/risers/impacts, usar `assets/sfx/game-cues/` para sonidos icónicos de otros videojuegos (p. ej. baja/kill de Apex Legends). *(Nota: revisar licencias si el canal escala a monetización/reclamos en YouTube.)*
- [ ] **Plan B de NLE:** evaluar **DaVinci Resolve (gratis)** solo si en la prueba piloto `FilmCraft` se queda corto en *speed-ramping*, color o mezcla de audio.
