---
name: video-ref-review
description: Revisa a fondo videos de referencia (YouTube, Reels o MP4 locales) combinando audio/transcripción con inspección real en imagen de cada minuto que referencia algo visual (miniaturas, splits, luz, texto, errores IA, comparativas). Usar siempre que el usuario pida analizar un video de referencia o sacar aprendizajes aplicables al proyecto.
---

# Video Reference Review (audio + imagen real)

Nunca resumas un video de referencia solo por audio o transcripción cuando el autor señala algo en pantalla (*"mira esta miniatura"*, *"este corte"*, *"compara con..."*). Extrae el cuadro exacto y **míralo como imagen** antes de afirmar qué contiene.

## Flujo paso a paso

1. **Descargar a carpeta temporal (nunca a git ni a exports)**
   - Usa un directorio temporal/scratch fuera del repo (o `references/` solo si se pide guardar la referencia en local y está en `.gitignore`).
   - Obtén metadatos (`title`, `channel`, `duration`, `upload_date`, `description` / capítulos), audio y video a `≤ 720p` (suficiente para leer miniaturas y texto sin inflar disco):
     ```powershell
     $out = "$env:TEMP\ref-review\<slug>"
     New-Item -ItemType Directory -Force -Path $out | Out-Null
     yt-dlp --dump-json --skip-download "<URL>" | ConvertFrom-Json | Select-Object title, channel, duration_string, upload_date, description | Format-List
     yt-dlp -f "bestaudio[ext=m4a]/bestaudio" -o "$out\audio.%(ext)s" "<URL>"
     yt-dlp -f "bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/best[height<=720][ext=mp4]/best[height<=720]" --merge-output-format mp4 -o "$out\video.mp4" "<URL>"
     ```
   - Si YouTube devuelve **HTTP 429** en subtítulos o un bloqueo anti-bot/CAPTCHA, **no** intentes rodearlo: para subtítulos 429 lee el audio directo; si el video mismo está bloqueado, detente y repórtalo.

2. **Escuchar / transcribir y mapear marcas visuales**
   - **Antigravity:** leer `audio.m4a` completo con `read_file` (`AudioOptions`, hasta `1 800 000 ms` = 30 min por ventana).
   - **Claude Code / CLI:** usar `tools\transcribe.ps1` sobre `audio.m4a`.
   - Mientras procesas el audio, anota una lista de marcas con referencia visual: `MM:SS | Qué dice | Qué se muestra` (miniaturas, splits, comparativas bueno vs. malo, luz/encuadre, títulos, texto en pantalla, imágenes IA, gráficos, intros).

3. **Extraer cuadros nítidos en los minutos marcados**
   - Para cuadros exactos a resolución nativa (`720p`):
     ```powershell
     $shots = @(
       @{t="00:01:01"; n="01_01m01s_ejemplo.jpg"}
     )
     New-Item -ItemType Directory -Force -Path "$out\frames" | Out-Null
     foreach ($s in $shots) {
       ffmpeg -hide_banner -loglevel error -y -ss $s.t -i "$out\video.mp4" -frames:v 1 -q:v 2 "$out\frames\$($s.n)"
     }
     ```
   - Si una captura cae en una transición o antes del gráfico, vuelve a extraer `±2 s`.
   - Para vista general de ritmo/cortes de todo el video (sin marcas puntuales), **reutiliza** `agency-video-suite\tools\make-ref-sheets.py` en lugar de escribir otro script.

4. **Inspeccionar visualmente cada cuadro**
   - Abre cada JPG extraído (`read_file` con `MediaResolution: "medium"`, o `"high"` si hay texto diminuto).
   - Evalúa solo **hechos visibles**: composición, foco, separación sujeto–fondo, iluminación facial/sujeto, paleta, cantidad de textos, typos, *strokes*/flechas de adorno, *splits* con o sin propósito, calidad de assets (real/3D vs. imagen IA genérica), alineación de tono (*vibe match*) y métricas visibles (vistas, `VPH`, `×` multiplicador).
   - Si un texto o número no se lee con claridad, decláralo ilegible en vez de adivinarlo.

5. **Contrastar contra `video-ia` y entregar informe corto**
   Entrega siempre 4 bloques concisos:
   1. **Puntos relevantes** (con timestamp `MM:SS`).
   2. **Evidencia visual observada** (timestamp → archivo/referente → qué se ve realmente y por qué funciona o falla).
   3. **Brechas en nuestro sistema** (citando archivo/regla exacta en `_shared/` o la suite; distinguir lo que ya está cubierto de lo que realmente falta).
   4. **Ajustes mínimos recomendados** (priorizados y concretos; sin inflar docs ni crear abstracciones innecesarias).

   Si el referente es de **otro nicho**, incluye además la ficha conceptual de 5 campos de `references/README.md`:
   `| Referente | Concepto en 1 frase | Objetivo | Progresión | Incertidumbre | Payoff |`

## Reglas de higiene

- **Cero commits de terceros:** frames, clips y audios de referencia jamás se suben a git ni se copian a plantillas/exports.
- **No duplicar herramientas:** usa `ffmpeg` directo para timestamps exactos y `make-ref-sheets.py` para *contact sheets*.
- **Honestidad de fuente:** distingue principios/opiniones del autor de métricas verificadas.
