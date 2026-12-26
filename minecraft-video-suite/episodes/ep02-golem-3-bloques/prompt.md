Episodio ep02-golem-3-bloques ("Los 3 bloques contra el Iron Golem"), siguiendo el WORKFLOW.
Short vertical 1080x1920 @ 24 fps, 30-40 s, en español latino, todo en Blender 4.5 vía MCP, con voz en off.

Antes de nada lee AGENTS.md, docs/WORKFLOW.md, ../_shared/WORKFLOW.md, docs/PIEZAS.md y los skills mc-blender-cinematic, storyboard, script-method, mc-style-speedsilver e ig-growth-mckeaveney. Crea el episodio copiando episodes/_template en episodes/ep02-golem-3-bloques sin borrar este prompt.md.

## Concepto (una sola idea)
Un jugador aplica el truco clásico de Minecraft para sobrevivir a un Iron Golem: apilar 3 bloques de tierra. Confía al 100% en que ahí arriba es intocable y se burla… hasta que el Golem se cansa, rompe la regla y pone un bloque de tierra debajo de sus propios pies para alcanzarlo.

- **Tono:** Comedia seca y de timing (mismo ADN que test-1.0-mc). Cero slop gen alpha ni chistes infantiles.
- **Quién habla:** Narrador externo en tercera persona/pasado, voz grave, pausada y seria de documental o tráiler (el humor nace del contraste entre la solemnidad de la voz y lo absurdo de lo que pasa). El jugador es mudo.
- **Estructura (Hook → Buildup → Payoff → Loop):**
  - Hook (0–3 s): El jugador golpea por error a un aldeano (ej. queriendo abrir una puerta o tradear). Corte seco al Iron Golem girando la cabeza hacia él con sonido metálico. Pregunta mental inmediata: si todos sabemos cómo sobrevivir a un Iron Golem, ¿qué va a salir mal?
  - Buildup (3–25 s): Persecución seria + el jugador apila 1, 2, 3 bloques de tierra con calma absoluta, se cruza de brazos arriba y le tira una flor (o se burla) mientras el Golem no llega por centímetros. Interrupción de patrón cada 5–8 s.
  - Payoff (25–35 s): Silencio incómodo (música cortada en seco). El Golem mira la flor, mira al suelo… coloca 1 bloque de tierra debajo de sus propios pies y sube con un golpe seco.
  - Cierre / Loop (35–38 s): El jugador se congela en sorpresa y el Golem inicia el swing hacia arriba (corte seco al golpe o cielo en loop).

Todo lo demás lo inventas tú: los cuadros, las cámaras, las poses, el ritmo exacto y los remates. No te dicto planos.

## Reglas y assets reales
- **Una sola idea:** no metas la trama triste de "no cabe en las puertas"; esto es 100% comedia seca sobre el truco de los 3 bloques.
- **Rigs permitidos:**
  - Jugador: `assets/rigs/Simple Rig - Boxscape-TheDuckCow.blend` (rígido; prohibido `Player FancyFeet` y caras en malla). Permitidas caras 2D planas con `face()` de `tools/blender/mc_faces.py`.
  - Iron Golem: `%APPDATA%\Blender Foundation\Blender\4.5\scripts\addons\MCprep_addon\MCprep_resources\rigs\friendly\Iron Golem - Trainguy.blend`.
  - Aldeano: `%APPDATA%\Blender Foundation\Blender\4.5\scripts\addons\MCprep_addon\MCprep_resources\rigs\friendly\villager - Boxscape.blend`.
- **Texturas y entorno:** Bare Bones (`assets/texturepacks/BareBones`, interpolación `Closest`), `Dynamic Sky` azul tráiler y aldea base reutilizando `tools/blender/mc_sets.py` (`village`, `meadow`) + `mc_lib.py` / `mc_moves.py` / `mc_episode.py` / `mc_shots.py`.
- **Cadencia:** `C2` en personajes/mobs (cámara, partículas y objetos en vuelo a 24 fps continuos; sin motion blur). Dolly zoom solo si llega hasta el corte. Al romper/poner bloques, nunca encogerlos (`mc_lib.crack` / `chips` / `mc_moves.put`).
- **Referencias obligatorias antes del storyboard:** `references/speedsilver-sword4000-style.md` (§2, §4.1, §7, §8, §9.1, §10), `references/dimaxxing-style.md` (§3, §4, §5, §7), `references/cadencia-variable.md` y `../_shared/IMPECCABLE-VIDEO-FLOOR.md`.
- **Facts:** si mencionas la altura exacta de ataque del Iron Golem o la regla de 3 bloques, verifícalo y anótalo en `facts.md` (`script-proof`).
- **Guion y voz:** 80–105 palabras, obligatorio pasar por el skill `humanizer` antes de generar la voz guía (`_shared/tools/voice-guide.py` con voz `es-419-commercial-4` y `--style` grave/pausado de documental con humor seco). Después pasar `../_shared/tools/voice-clean.py` para silenciar respiraciones sin mover tiempos. Subtítulos según `assets/subtitulos.json` (blanco con contorno oscuro arriba ~430 px; el remate solo en amarillo y más grande).
- **Sonido por capas:** (1) sonidos propios del juego extraídos con `tools/mc-assets.ps1` + `tools/mc_sfx.py` (`edit/sfx-minecraft.wav`), (2) sonidos externos libres desde `../_shared/assets/sfx/` (`edit/sfx-externos.wav`). En slow-mo bajar pitch y no encimar impactos.
- **Revisión y render:** `tools/backup-scene.ps1` antes de mutar `.blend`; `../_shared/tools/check_scene.py` antes de enseñar borrador; render final limpio en Colab con GPU L4 (`tools/colab-render.ps1`, primero prueba de ~24 cuadros en el plano más exigente; si falla 3 veces seguidas parar y avisar; verificar que no queden sesiones abiertas).
- **Entrega:** una etapa a la vez con aprobación (`WORKFLOW.md`). Primero entrega historia (`brief.md` con 10 hooks y top 3, `script.md` con `humanizer`, `facts.md`, `edit/voice.wav` limpia y `boards/storyboard.md` escrito) y **párate a esperar aprobación** (preguntando si la lámina será en Blender o con imagen generada). El trabajo termina en el proyecto `edit/ep02-golem-3-bloques.fcproj` abierto y guardado en FilmCraft (`montaje.py` + `open-suite.ps1 -Only FilmCraft`). **No exportes hasta que te lo pida.**
