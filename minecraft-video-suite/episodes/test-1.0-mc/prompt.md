Episodio **test 1.0** ("Mundo al revés") en `minecraft-video-suite`. Short vertical 1080x1920 @ **24 fps** (escena de Blender, FilmCraft y export), 30-40 s, en español latino, todo en Blender 4.5 vía MCP, con voz en off.

Antes de nada lee `AGENTS.md`, `docs/WORKFLOW.md` y los skills `mc-blender-cinematic`, `storyboard`, `script-method`, `mc-style-speedsilver` (con `references/`). Crea el episodio copiando `episodes/_template` en `episodes/test-1.0-mc` sin borrar `prompt.md`.

## Concepto
Un jugador entra a un mundo donde todo está al revés: los mobs hacen con él lo que los jugadores hacen con ellos. Es comedia. Lo que ya decidí:
- Lo primero que nota es que un mob pasivo se porta raro. Un pollo que le tira huevos.
- Después llega a una aldea. Un aldeano lo encierra en un cubículo y lo hace tradear: el chiste de los trading halls, donde los jugadores esclavizan aldeanos, pero al revés. Este es el gag grande y el remate.
- Todo con voz en off, porque el video también sirve para probar la voz.
- **Quién habla:** un narrador externo, no el jugador. El jugador es mudo y no tiene diálogo. La voz cuenta la historia como en esos videos de "en este mundo...", con tono de documental o tráiler en serio, que choca con lo absurdo de lo que se ve. El humor viene de ese contraste y de los giros.

Todo lo demás lo inventas tú: la historia completa, los cuadros, las cámaras, el ritmo, los remates y el final. Puedes añadir un beat si mejora el chiste. No te dicto planos.

## Reglas
- Sin datos en pantalla ni precisiones de juego. Es ficción. Si dices algo real del juego, verifícalo y anótalo en `facts.md`.
- Sin slop gen alpha ni humor infantil (nada de skibidi, brainrot ni Kpop Demon Hunters). Humor seco y de timing.
- Hook: algo raro pasa antes de los 3 s. El gag del pollo cae antes de los 10 s. El del aldeano es el remate.
- Jugador con `assets/rigs/Simple Rig - Boxscape-TheDuckCow.blend`, rigs planos sin cara. Emoción solo con pose y movimiento. Prohibido `Player FancyFeet` y texto a 3D.
- Mobs: rigs de MCprep en `%APPDATA%\Blender Foundation\Blender\4.5\scripts\addons\MCprep_addon\MCprep_resources\rigs\` (`passive\Chicken - Trainguy.blend`, `friendly\villager - Boxscape.blend`, y los que necesites).
- Texturas: `assets/texturepacks/BareBones` (hay `egg.png` y `emerald.png` en `textures/item/`), interpolación `Closest`. `assets/worlds` está vacío: arma la aldea con bloques Bare Bones; si hace falta un mundo real de Mineways, pídemelo.
- Estética: Impeccable (`../_shared/IMPECCABLE-VIDEO-FLOOR.md`), tráiler de Minecraft, con `Dynamic Sky`, sol suave y `Glare` en `Bloom`.

## Voz (audio primero)
- La voz de este test es una **guía temporal**. Yo grabaré la mía después y reemplazará a la guía, así que estructura la animación en beats ligados a frases, para poder retemporizar. No sincronices al milisegundo con la guía.
- Guion del narrador, en tercera persona (nada en primera persona ni diálogo del jugador), de unas 80-105 palabras (la guía habla ~2.7 palabras/s). Escríbelo para decirlo en voz alta. **Es obligatorio pasarlo por el skill `humanizer` (invócalo con la herramienta Skill) antes de generar la voz y otra vez si cambias el guion.** Deja en el informe que se aplicó.
- Genera la guía: `python _shared/tools/voice-guide.py --text <guion.txt> --out episodes/test-1.0-mc/edit`. Usa la voz `es-419-commercial-4`, ya fija por defecto, pero pasa un `--style` propio de narrador serio de documental o tráiler, de voz grave y pausada y con humor seco (el estilo por defecto del script es de YouTuber cercano y no encaja aquí). La clave está en `.env`: no la imprimas ni la copies.
- Tiempos por palabra: `tools/transcribe.ps1` tiene la ruta rota y no lo toques. Usa directamente `C:\Users\Maldonado\Documents\Projects\_archivo\studio-motor-video\workers\audio\.venv\Scripts\python.exe cli.py transcribe <wav> --asr parakeet` desde esa carpeta `workers\audio` (funciona, ~4 s). Avísame de la ruta rota en tu informe.

## Orden y puertas (respétalas)
1. Método SCRIPT completo: `brief.md`, `script.md`, `facts.md`. Máximo 3 preguntas cortas si algo es ambiguo.
2. Voz guía y transcripción.
3. **Storyboard escrito** en `episodes/test-1.0-mc/boards/` según el skill `storyboard`. **Párate aquí.** No generes imágenes ni animes hasta que yo lo apruebe. Cuando lo apruebe, pregúntame si el visual es real (Blender) o generado.
4. Blender: `tools/backup-scene.ps1` antes de mutar. Fija la escena a 24 fps desde el inicio. Renderiza solo 2 frames clave por plano en la PC y pásalos a revisión **antes** de la secuencia completa.
5. **Render completo en Colab** (esta vez sí, para salir más rápido), según `docs/COLAB.md`:
   - Antes: `wsl -e bash -lc "colab usage; colab sessions"` para confirmar saldo y que no queden sesiones abiertas. Si hay sesiones viejas, avísame, no las cierres tú.
   - Lanza: `powershell -ExecutionPolicy Bypass -File tools\colab-render.ps1 -Blend episodes\test-1.0-mc\blender\<escena>.blend -Gpu L4`. Antes de lanzarlo, prueba un tramo corto con `-Start` y `-End`.
   - Todas las texturas deben ir empaquetadas y sin librerías enlazadas, o el script se detiene.
   - Tras el render, comprueba que la sesión se cerró. Al terminar, revisa 1-2 frames, no todos. Si Colab falla 3 veces, avísame y no sigas gastando unidades.
   - Con 24 fps, 30-40 s son 720-960 frames. Cuéntalos antes de lanzar.
6. SFX con `node ../_shared/tools/sfx-find.mjs <palabras> --free`. Sin camas en loop; SFX reales y dispersos sobre acciones visibles. Baja el pitch en slow-mo.
7. Montaje con la voz guía, `tools/master-audio.ps1`, `tools/qa-export.ps1` y revisión con `video-jury` sobre el `.mp4`.

## Entrega
Responde en 3 líneas: estado, ruta del `.mp4` y el resultado de `qa-export`. Anota en `brief.md` qué cambiar cuando entre mi voz.
