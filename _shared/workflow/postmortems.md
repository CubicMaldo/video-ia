# Postmortems — Errores que ya pasaron (Flujo común)

Registro histórico del [flujo común](../WORKFLOW.md). **No hace falta leer este archivo durante producción**; se consulta al auditar fallos o agregar comprobaciones automáticas.

| Qué pasó | Qué lo evita ahora |
| :-- | :-- |
| Respiraciones en la voz | `voice-guide.py` lo pide al generar y `voice-clean.py` las silencia |
| Voz y mezcla hechas por script, sin poder editarlas | `montaje.py` arma el proyecto de FilmCraft |
| Sonidos en un solo archivo: al recortar el video había que pedir ayuda para todo lo demás (`ep02-golem-3-bloques`) | `sfx_mix.py` guarda un archivo por sonido y `montaje.py` los pone sueltos desde la primera capa |
| Exportar con el borrador todavía en el timeline | `export-timeline.ps1` se detiene |
| Aplicaciones abiertas, pero sin control | `open-suite.ps1` |
| La voz tapada por un golpe | `montaje.py` baja los sonidos; en frases clave, adelantar la frase recortando pausas |
| Frases que se pisan, subtítulos de un parpadeo o que no caben | `montaje.py` se detiene y dice cuál |
| Pico de audio por encima de 0 en FilmCraft | `master-audio.ps1` siempre después de exportar |
| Cámara a saltos, objetos que se encogen o extremidades dobladas en Blender | `check_scene.py` da FALLO |
| Dos tomas seguidas con el mismo encuadre, partículas cortadas, pies que resbalan, cuerpos dentro de bloques, piezas que parpadean o arranques en falso (`ep04-sift` v6 a v8) | `check_scene.py` y `mc_shots.py borrador` dan AVISO; cada uno se corrige o se justifica antes de entregar |
| FilmCraft exportaba con otra extensión y había que repetir el proceso a mano | `export-timeline.ps1` |
| Exportar sin los últimos cambios del usuario | `export-timeline.ps1` compara con el autoguardado |
| Recomendar con una respuesta de YouTube de 2024 | Regla de publicación: fuente vigente o decir que no la hay |
| Dos sesiones corrigiendo lo mismo a la vez y cambios de modelo a mitad de bloque (`ep02-golem-3-bloques`) | `workflow/ahorro-contexto.md`; `token-report.py` los señala |
| Un borrador reemplazaba el video final | `render-episode.ps1 -Quality draft` escribe `borrador-<ep>.mp4` |
| Frame 0 neutro sin conflicto visible en silencio (`test-1.0-mc`, `ep03`) | Test del primer frame sin sonido (`0–1 s`), premisa en `≤ 5 s` y cero aire muerto al arranque en `storyboard`, `script-hooks` y `video-jury` |
| Cola de 2,3 s en silencio tras el remate final y premisa solo para *hardcore* (`test-1.0-mc`) | Cierre en seco en `script-structure`/`storyboard` y prueba de ampliación en `script-brief` |
| Referencias guardadas solo en prosa → plantillas planas improvisadas (`ccleaf` lote 1, `agency-video-suite` v1) | Referencias medidas cuadro a cuadro en `references/<nicho>-animation-patterns.md` + librería `docs/PIEZAS.md` + *benchmarks* visuales v3 sobre escena real |
| Assets sin licencia o fuera de sitio (`sources.txt`, mapa a `5,9 km`, MP3 en `Downloads/`) | Gate de licencias/coordenadas en etapa 1; copiar audio a `episodes/<ep>/edit/`; doble export con `_sin-cancion.mp4` si la música no tiene licencia |
| Dos SFX encimados saturando por encima de `0 dB` y SFX tapando música (`ep03`) | Revisar pico sumado (atenuar capas redundantes `−3,5` a `−7 dB`) y aplicar ducking `~−6 dB` en SFX durante tramos con música |
| `30 fps`, cortes secos y holds quietos en piezas puras de UI motion (`candela-promo` v1) | `60 fps` por defecto en UI motion puro (`suite.json`), continuidad (`morph`/`whip`/`arc`), solape cruzando el corte y `tempo.py` integrado en `qa-export.ps1` |
| Error corregido a mano dos veces y MCPs globales inflando contexto o abriendo proyectos viejos | Regla de los 2 fallos (pasa a check automático), MCPs aislados al proyecto y `open-suite.ps1` |
| Fallos de historia vistos con la animación completa: el 64 % del trabajo de `ep04-sift` fue rehacer | Boceto animado aprobado antes de la lámina |
| Ocho borradores, varios con un solo cambio (`ep04-sift`) | Una lista de cambios por versión |
| El PC se suspendió 7 h 24 min con el agente trabajando solo (`ep04-sift`) | `mc_shots.py` y `colab-render.ps1` lo mantienen despierto; `request_keep_awake` en lo demás |
| 8 minutos de sonidos externos esperaron 13 h la aprobación de los propios (`ep04-sift`) | Las dos capas se entregan juntas |
| `token-report.py` no contaba subagentes ni Antigravity | Cuenta subagentes en Claude Code y soporta transcripts de Antigravity |
| Salidas más flojas en Antigravity que en Claude Code por falta de aislamiento de bloque, reglas largas y workspace abierto en raíz | Paridad de sesiones (`invoke_subagent` / `start_session`), «Disciplina común de ejecución», `WORKFLOW.md` modular y router en raíz `video-ia/AGENTS.md` |
| *Packaging* (título + miniatura/portada) decidido recién en etapa 11, sin test de 1 oración ni experimento único por episodio (`ep04-sift` 82,7% apertura vs. `ep03` 45,7%) | Validación de idea (1 oración + *stakes*), packaging pre-guion y único experimento en `brief.md` (etapa 2), `0–30 s` sin setup en `script-structure`, `craft_check` en `retention-tracker.csv` y `references/hooks-swipe.md` |
| Desalineación entre reglas y scripts (`qa-export.ps1` a `2.5 s` / `-1.0 dBTP`, `export-timeline.ps1` a `24 fps`, rutas de Blender `4.5.18` repetidas, skill `ig-growth-mckeaveney` sin enlazar) | `suite.json` por suite, `paths.ps1`/`paths.py`, `tempo.py` dentro de `qa-export.ps1`, `sync-suites.ps1` y `run-tests.ps1` (`2026-12-26`) |
| `ep04-sift` exportado y publicado sin marca de agua del canal (`@cubic.tron`) | Regla **IMPORTANTE** de marca de agua obligatoria pre-export (opacidad `~25–35 %`, zona segura interior) en `sonido-y-montaje.md` y `minecraft-video-suite/docs/WORKFLOW.md` (`2026-12-26`) |
