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

## Tesis actual (2026-12-28)

Shorts de comedia 3D de Minecraft, narrados en primera persona.

- **Riesgo, un solo mod:** el tema depende del lore de The Sift.
- **Riesgo, tendencia:** el hit (`ep04-sift`) puede venir en parte de que el Sift llega oficialmente en 2027. Es una inferencia, no está medido.
- **Experimento `ep06`:** una premisa que se entienda sin conocer el Sift.
- **Pendiente de decisión del usuario:** el paso a videos largos. Opción a plantear: compilar capítulos de la serie.

## Decisiones y pendientes

- [x] **Formato actual:** Shorts de comedia animados en Blender, con Steve de protagonista (`episodes/test-1.0-mc`, `ep02`, `ep03`, `ep04-sift`).
- [x] **Referencias reales:** en `references/`, con índice en su README.
- [x] **Idioma y voz:** español latino, humor seco, la misma voz en todos los episodios.
- **Estrategia SFX:** priorizar impacto y reconocimiento en edición — además de UI/whooshes/risers/impacts, usar `assets/sfx/game-cues/` para sonidos icónicos de otros videojuegos (p. ej. baja/kill de Apex Legends). *(Nota: revisar licencias si el canal escala a monetización/reclamos en YouTube.)*
- [ ] **Plan B de NLE:** evaluar **DaVinci Resolve (gratis)** solo si en la prueba piloto `FilmCraft` se queda corto en *speed-ramping*, color o mezcla de audio.
- [x] **Música por verificar (verificada 2026-12-28):** ninguna página consultada garantiza que no haya reclamo de Content ID; prueba cada tema subiendo el Short en privado.
  - **Añadidos en `_shared/assets/music/`** (crédito obligatorio en la descripción): [LEMMiNO](https://www.lemmi.no/music) (11 temas, CC BY-SA 4.0); [Creo](http://faq.creo-music.com/) (13 temas CC BY 4.0; su FAQ permite además otros con atribución, sin bajar); [Purrple Cat](https://purrplecat.bandcamp.com/) (10 temas CC BY-SA 4.0; sus temas recientes o de sello no). BY-SA: al sincronizarlo, el video cuenta como obra derivada y debe compartirse también bajo BY-SA.
  - [ ] **Bajados (pedido del usuario, 2026-12-28), falta probarlos en un video propio en privado:** 45 temas de los descartados (HOME 12, 009 Sound System 10, Tobu 10, Terraria 13) en `_shared/assets/music/<mood>/uso-no-claro/`, marcados `uso no claro` en `INDEX.csv`. No van en ningún video publicado.
  - [x] **Música organizada por mood (usuario, 2026-12-28):** artista en el nombre y en `INDEX.csv`, con `use` y confianza del mood. Cómo elegir y qué pide cada licencia: «Música» en [sonido-y-montaje.md](../../_shared/workflow/sonido-y-montaje.md).
  - [x] **Moods confirmados en internet (usuario, 2026-12-28):** de los 119 en `baja`, 77 confirmados (11 `alta`, 66 `media`) y 42 siguen dudosos; 56 cambiaron de carpeta. La fuente consultada de cada uno está en la columna `mood_source` de `INDEX.csv`. Dudosos: HOME 11, Creo 5, LEMMiNO 4, 009 Sound System 4 y Ко$мон@вт 4 (solo dan género o etiquetas contradictorias; los de Ко$мон@вт son rap en ruso con voz), y 14 sueltos.
  - [ ] **Para oír antes de usar:** los 42 en `baja`. Las páginas de Jamendo de `Inspiring Ambient Motivation`, `Psycho` y `Epic Hip-Hop` (Soundrider/Dope) dan 404: comprobar su licencia antes de publicarlos.
  - **Descartados:** [HOME](https://midwestcollective.bandcamp.com/album/odyssey) (todos los derechos reservados); [009 Sound System](https://www.alexanderperls.com/) (sin licencia publicada); [Terraria](https://re-logic.bandcamp.com/album/terraria-soundtrack) (OST de pago, derechos reservados; solo una [respuesta de 2015](https://forums.terraria.org/index.php?threads/terraria-music-enabled-for-video.31361/) de Re-Logic pidiendo crédito, sin mencionar monetización ni Content ID); [Tobu](https://tobu.io/copyright) (sus páginas de uso dan 404 y sus descripciones remiten a resolver reclamos). Tobu en [NCS](https://ncs.io/usage-policy) sí permite monetizar con crédito, pero no garantiza que no haya reclamo y prohíbe la descarga automatizada: se baja a mano.
