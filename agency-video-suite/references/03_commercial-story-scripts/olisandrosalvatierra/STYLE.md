# Referencia de guiones, dirección creativa IA y audio: @olisandrosalvatierra

> **Rol:** referencia principal en **español** sobre **cómo dirigir edición/animación con IA (Claude) sin "cara de IA"**, **sincronía video ↔ música** y **estética editorial monocroma 2D/3D** con humor seco.
> **Método (2026-12-23):** inspección autenticada en navegador (`3/3` Reels totales del perfil, captions y métricas) + descarga pública vía `yt-dlp` sin cookies (`raw/*.mp4`, `24.3 MB`) + **`6` *spritesheets* reales** (`sheets/*_full-sheet.jpg`, `*_intro-1fps.jpg`, `analysis.csv`) + `tempo.py` + transcripción literal de los 3 audios.
> - **Hojas de cálculo incluidas:** [reels.csv](reels.csv) (`3` Reels) · [beats.csv](beats.csv) (`23` beats).
> - **Límite:** audio transcrito y medido (`LUFS`, `true_peak`, `silences`, cortes `scene > 0.18`); balance subjetivo de mezcla no juzgado de oído.

---

## 1. Perfil y métricas (`2026-12-23`)

| Campo | Dato observado |
| :--- | :--- |
| Autor / handle | `Lisandro Salvatierra \| AI & Automation` (`@olisandrosalvatierra`) |
| URL | `https://www.instagram.com/olisandrosalvatierra/reels/` |
| Perfil | `3` publicaciones · `310` seguidores · `0` seguidos · bio: `AI, Marketing, Automation & Tracking · 23y · Documenting the journery, sharing the lessons` |
| Link en bio | `lisandro-bio.pages.dev` (no visitado) |
| Outlier principal | `DhRbXm7DttJ` (`20.8 K` views con `310` seguidores = **`67×`** · `759` comentarios / `894` likes = **`84.9%`** comment/like) |
| Formato común | `1080×1920` (`9:16`) @ **`30 fps`** · `-14.1 LUFS` en 3/3 · Etiquetas `Contenido de IA` + `Audio original` · **Paleta monocroma pura** (`#0A0A0A` ↔ `#F2F2F2`, cero gradientes violetas, cero glows neón) |

### Mediciones reales (`sheets/analysis.csv` + `tempo.py`)

| Reel | Duración | Cortes (`>0.18`) | Cortes/min | LUFS | Peak (dB) | Silencios `≥1s` | `tempo.py` mediana | `<1%` quieto | `≥8%` activo |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `01_quitar-cara-ia-edicion-claude_30fps.mp4` (`DhRbXm7DttJ`) | `110.02 s` | `3` | `1.6` | `-14.1` | `-1.9` | `0` | `4.2%` | `14.7%` | `29.3%` |
| `02_video-y-musica-se-hablen_30fps.mp4` (`DhTVtX4hyBM`) | `55.63 s` | `23` | `24.8` | `-14.1` | `-0.7` | `1` | `10.3%` | `3.5%` | `57.5%` |
| `03_miniserie-editar-con-ia_30fps.mp4` (`DhT4aqkhjgD`) | `62.40 s` | `1` | `1.0` | `-14.1` | `-2.4` | `0` | `8.2%` | `17.7%` | `50.5%` |

*(Lectura técnica de `tempo.py`: el Reel 1 marca `4.2%` de mediana porque el fondo sólido negro/blanco ocupa ~85% del cuadro mientras anima tipografía/objetos limpios en el centro, no por estar muerto; el Reel 2 con flips de polaridad y cortes al beat llega a `10.3%` y `<1%` en solo `3.5%`.)*

---

## 2. Consejos pertinentes extraídos de los videos (aplicables a `video-ia`)

| # | Consejo (de qué reel sale) | ¿Ya estaba en el repo? | Acción concreta |
| :- | :--- | :--- | :--- |
| 1 | **Dirección creativa explícita, no `"hazlo más profesional"`** (`DhRbXm7DttJ` `00:10–00:25`) | Parcial (`IMPECCABLE-VIDEO-FLOOR`) | Definir siempre tipografía, palabra destacada, recorrido visual, timing de revelación y sonido antes de generar. |
| 2 | **Una sola familia tipográfica legible en móvil para todos los subtítulos** (`DhRbXm7DttJ` caption + `00:29–00:35`) | Parcial (2 fuentes fijas/canal) | En `assets/subtitulos.json`: usar **1 sola familia** y variar tamaño/grosor/color sin saltar de fuente ni usar cursivas gratuitas. |
| 3 | **Destacar la palabra que cambia el sentido (el verbo, no siempre el número)** (`DhRbXm7DttJ` `00:36–00:43`) | **Nuevo** | En `"facturé 100 mil"` vs `"gané 100 mil"`, el número es igual: resaltar el **verbo/pivote de sentido** (`gané`), no el número por reflejo. |
| 4 | **Animar el recorrido/mecanismo, no ilustrar una palabra suelta** (`DhRbXm7DttJ` `00:45–01:01`) | **Nuevo** | Prohibido `"dijo dinero → moneda girando"`. Mostrar el mecanismo: **cuánto entró → a dónde fue → cuánto quedó**. |
| 5 | **No spoilear el resultado en el subtítulo antes de terminar la pregunta** (`DhRbXm7DttJ` caption #4) | **Nuevo** | Alinear subtítulos y revelaciones de UI para que no adelanten el *payoff* mientras se formula la pregunta o premisa. |
| 6 | **Pausa antes del resultado > otro efecto de sonido** (`DhRbXm7DttJ` `01:02–01:14`) | Refuerza `_shared/WORKFLOW.md` | Evitar SFX *"hasta en la coma"*. Reservar SFX para cambios importantes; usar silencio breve antes de mostrar el resultado. |
| 7 | **El corte cae con el golpe (retraso de `0.26–0.50 s` rompe la ilusión)** (`DhTVtX4hyBM` `00:18–00:25`) | Refuerza `video-pacing-edit` | Confirmar alineación exacta al beat (`40–190 ms` antes del pico); medio segundo tarde se percibe como lag. |
| 8 | **No cortar en todos los golpes: solo cuando cambia la idea** (`DhTVtX4hyBM` `00:26–00:35`) | **Nuevo (regla clara)** | Si la idea sigue, la escena sigue. Cortar en cada beat es *"alguien jugando con el interruptor de la luz"*. |
| 9 | **Música abajo cuando hablas, arriba en pausas** (`DhTVtX4hyBM` `00:36–00:41`) | Refuerza `_shared/WORKFLOW.md` | Si cuesta entender una palabra, la música sigue alta. Ducking claro en voz y subida breve en respiraciones/pausas. |
| 10 | **Prueba mute vs. con sonido** (`DhTVtX4hyBM` caption) | **Nuevo (check QA)** | Revisar el video primero mudo y luego con sonido; si se siente igual, la música está de adorno y hay que cambiarla o realinearla. |
| 11 | **Plan de edición en 5 campos por beat** (`DhTVtX4hyBM` `00:49–00:51`) | Refuerza `storyboard.md` | Verificar por beat: `Texto en pantalla · Palabra clave · Animación · Momento · Sonido`. |
| 12 | **CTA con entregable concreto por comentario en español** (3/3 Reels) | Valida `@tryholo.ai` en ES | Ratio `comment/like`: `84.9%` (`EDICIÓN`), `41.7%` (`MÚSICA`), `140%` (`MINISERIE`) usando un solo CTA directo al final. |

*(Consejos de la misma línea que **no** copiamos como regla fija: el ritmo de voz sintética sin mostrar rostro ni la estética monocroma pura como única paleta — en `agency-video-suite` cada cliente/marca conserva su paleta.)*

---

## 3. Patrones visuales observados (Anti-Slop Check)

### Qué **SÍ** adoptar
- **Flips de polaridad `#0A0A0A` ↔ `#F2F2F2`** para separar tesis, contraste y ejemplo sin necesidad de cajas ni bordes de neón.
- **Metáforas físicas literales por frase** (visto en *spritesheets*):
  - `DhRbXm7DttJ`: pila de monedas que entra (`$100 mil`) y baja a `1` moneda (`Quedó`); ícono de pausa `| |` + `Resultado $....` + dial `01:00`.
  - `DhTVtX4hyBM`: pistas `VIDEO` y `MÚSICA` separándose físicamente; claqueta sobre waveform (`Así.` vs `+0,26 s`); interruptor de luz con cursor; radio + teléfono sonando (ducking visual); tira de escenas del propio reel (`00:41–00:45`).
  - `DhT4aqkhjgD`: tarjeta `1 cuota` desplegándose en abanico de `9 cuotas`; cinta `"dos veces"` en infinito 3D (`00:26–00:28`); **transición 2D → 3D** de disco de vinilo plano a tornamesa 3D real (`00:32–00:36`).
- **Interacción real con cursor** sobre pills de comentario (`EDICIÓN`, `MÚSICA`, `miniserie`) y botón `Denunciar` del remate (`DhT4aqkhjgD` `00:59`).
- **Humor seco / autoconsciencia** en vez de tono gurú (`"Mi aporte vocal de hoy fue no abrir la boca"`, `"Si en algún momento te pregunto cuánto estás dispuesto a invertir en ti mismo, puedes denunciarme"`).

### Qué **NO** adoptar
- Prometer herramientas/skills aún no listas en CTA sin fecha clara si se usa para marca real.
- Usar **siempre** blanco/negro monocromo en clientes con identidad de color propia.
- `true_peak -0.7 dB` en `DhTVtX4hyBM`: mantener nuestro estándar **`≤ -1.5 dBTP`**.

---

## 4. Transcripciones literales (ES)

### Reel 1 — `DhRbXm7DttJ` (*Cómo quitarles la cara de IA a los videos editados con Claude*, `110.02 s`)

> ¿Por qué algunas animaciones hechas con Claude parecen comerciales de Apple y las tuyas tienen esa cara de video hecho por inteligencia artificial? Porque fíjate, puedes escribir 30 líneas de prompt describiendo una escena y resumir toda la dirección creativa del video en tres palabras: *"hazlo más profesional"*. Y ahí toca rezar para que Claude tenga el mismo gusto que tú, ¿no?
>
> De ahí sale esa letra cursiva que nadie pidió, los subtítulos saltando palabra por palabra y un efecto de sonido hasta en la coma. En los subtítulos, por ejemplo, el color y el tamaño del texto sirven para destacar justo esa palabra que cambia el sentido de la frase. Entre *"facturé 100.000"* y *"gané 100.000"*, la diferencia está en el verbo, una diferencia que muchos vendedores de cursos prefieren dejar en letra pequeña.
>
> Y en las animaciones, un error muy común es intentar ilustrar una palabra suelta. Dijiste "dinero", listo: ahí viene una moneda girando. Pero lo interesante sería animar el recorrido de ese dinero: cuánto entró, a dónde fue y cuánto quedó de verdad.
>
> Y lo mismo vale para los efectos de sonido. Un efecto de sonido sirve para llamar la atención sobre un cambio importante. En cambio, una pausa antes de mostrar el resultado crea expectativa. Según lo que haya quedado, hasta merece un minuto de silencio.
>
> Y justamente para quitar esa cara de edición hecha por inteligencia artificial, estamos creando una skill para Claude. Este mismo video está hecho con inteligencia artificial. La idea es que edite el video, cree las animaciones en 2D y 3D, sincronice los efectos de sonido y elija hasta la música que mejor va con cada video. Y lo más gracioso es que te estoy contando todo esto sin abrir la boca. Hasta la voz que estás escuchando es de una inteligencia artificial. Y todo este proceso lo estamos metiendo dentro de la skill. Entonces, comenta **EDICIÓN** aquí abajo y te aviso cuando la skill esté lista.

*(Nota del caption sobre el punto 4: «Si el subtítulo muestra el resultado antes de que termines la pregunta, adiós curiosidad.»)*

### Reel 2 — `DhTVtX4hyBM` (*Cómo hacer que tu video y tu música se hablen*, `55.63 s`)

> ¿Por qué algunos videos hechos con Claude parecen un tráiler de Netflix y el tuyo parece tener la radio prendida en el cuarto de al lado? Porque fíjate, pasas una hora buscando la canción, la pones de principio a fin y listo. Y la canción va por un lado y tu video por el otro, como dos personas que no se hablan en una fiesta.
>
> Primero, el corte tiene que caer con el golpe de la música, así. Medio segundo tarde y ya parece que se te fue el internet.
>
> Segundo, no cortes en todos los golpes, guárdalos para cuando cambia la idea. Si no, eso ya no es ritmo, es alguien jugando con el interruptor de la luz.
>
> Y tercero, cuando hablas, la música baja, como en tu casa cuando suena el teléfono.
>
> Este video también está hecho con AI, la voz, las escenas y cada corte que acabas de sentir. Comenta **MÚSICA** y te mando gratis una skill para Claude que arma el plan de edición de tu guion. Y ya puedes apagar la radio del cuarto de al lado.

*(Nota del caption: «Una prueba rápida: mira tu video sin sonido y después con sonido. Si se siente igual, la música está de adorno.»)*

### Reel 3 — `DhT4aqkhjgD` (*Miniserie gratis para editar con IA*, `62.40 s`)

> La mayoría te muestra gratis el video que editó con Claude. Ahora, para enseñarte cómo lo hizo, te cobra. Comentas *"cómo"* y cuando abres el mensaje directo, ya estás eligiendo en cuántas cuotas quieres pagar. La automatización, por cierto, está para felicitarla.
>
> Entonces, lo que decidí hacer fue armar una miniserie totalmente gratis aquí en el perfil, para que empieces a jugar con la edición de video usando Claude. ¿Sabes esos videos que ves dos veces solo para entender cómo una escena se convirtió en la otra? Pues esas transiciones se pueden hacer con Claude. Mezclar la animación en 2D con 3D y encima encajar todo en el ritmo de la música. Y lo bueno es que vamos a empezar por lo básico. Te voy a mostrar cómo tomar un audio que grabaste en tu propio celular y convertirlo en tu primer reel.
>
> Y lo único que te voy a pedir a cambio es que me sigas y comentes **miniserie** aquí abajo. Ahí te aviso por mensaje directo cuando se estrene la serie y cada vez que salga un video nuevo. Ahora, si en algún momento te pregunto cuánto estás dispuesto a invertir en ti mismo, puedes denunciarme.
