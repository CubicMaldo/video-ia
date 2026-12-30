# Reglas de Publicación, Retención e Iteración

Módulo del [flujo común](../WORKFLOW.md). Léelo solo en la **sesión principal** durante las etapas **11 y 12** (y en diagnóstico con `script-track`).

## Master y plataformas
- **Un solo master multiplataforma (`CRF 14`):** un archivo `1080×1920` (o `1920×1080`) con zonas seguras respetadas y master a `-14 LUFS` / `≤ -1,5 dBTP` sirve para YouTube Shorts, TikTok e Instagram Reels (subiendo siempre el master nativo limpio, nunca re-descargado).
- Antes de recomendar algo sobre una plataforma, buscar la norma vigente y decir su fecha. Si solo hay una fuente antigua, decirlo y no apoyar la recomendación en ella.
- Avisar si la marca de agua o un gráfico quedan donde la interfaz de Shorts/Reels/TikTok los tapa.

## YouTube Shorts y Reels
- **Portada en grilla:** priorizar idea y primer segundo sobre horario o frecuencia de subida; añadir 1–3 hashtags cortos en el título es opcional de bajo esfuerzo (evitar hashtags genéricos en inglés que desvíen tráfico a TV pasiva; vigilar el `%` de dispositivos en Studio). Al elegir el frame de portada (ícono de lápiz en Shorts o cover en Reels), **comprobar cómo queda recortado en la grilla del perfil (`3:4` / `9:16`)** para que no se corte ni el sujeto ni el texto clave.
- **Primeros comentarios sin dañar el algoritmo:** al publicar, **no compartir el enlace con amigos** (baja retención inicial y ensucia el perfil de audiencia). Dejar un comentario fijado desde el minuto 0 con pregunta de fricción mínima (1–3 palabras, pasada por `/humanizer`) y responder rápido los primeros 5–10 comentarios.
- **Higiene de cuenta nueva o inactiva (YouTube):** verificar teléfono y confirmar los **3 niveles activos en Acceso a funciones** (estándar, intermedias y **avanzadas**, *Feature Eligibility*) en YouTube Studio antes de subir; espaciar subidas (no volcar un lote entero en una misma hora).

## TikTok (específico)
- Subir siempre el **master limpio nativo** (nunca un archivo descargado de YouTube/Instagram ni con marcas de agua externas).
- **Clasificación / búsqueda (*TikTok SEO*):** incluir palabras clave del nicho (p. ej. `Minecraft`, tema, formato) en el **caption**, los **hashtags** y, cuando encaje, en el **texto en pantalla** del arranque para que el primer micro-lote llegue a la audiencia correcta.
- Cada video se evalúa por separado contra su mismo tema: un video flojo no condena al siguiente, y mantener el nicho ayuda a que espectadores recientes vuelvan a verlo.
- No borrar ni resubir un video por bajas vistas en la primera hora (puede estar en revisión automática); revisar primero *Estado de la cuenta*, banner de *No elegible para Para Ti* y fuente de tráfico (*Para Ti* vs. *Perfil*).

## Reporte post-publicación (16–24 h y día 7) y métricas madre
- Al publicar, anotar en el tracker el título, la portada y el CTA usados (`title`, `cover`, `cta`).
- Repetir la lectura al **día 7** y actualizar la fila.
- La mediana y `hit_ratio` se calculan con **vistas interesadas** (`engaged_views`): desde el 24-ago-2026 las vistas públicas cuentan desde el primer cuadro ([YouTube Blog, 19-ago-2026](https://blog.youtube/inside-youtube/engaged-views-youtube-explained/)). Las filas sin ese dato se calcularon con vistas públicas; no mezclar las dos.
- Consultar Ask Studio pidiendo solo números reales (vistas, interesadas, se quedaron vs. deslizaron, duración promedio, `%` reproducido, interacción `%`, fuentes, dispositivos y cuello de botella) y guardarlos en `episodes/retention-tracker.csv` junto con **`craft_check`** (si idea, packaging, intro y ritmo mejoraron frente al episodio anterior — en los primeros 10–20 videos, medir progreso de habilidad, no solo vistas) y **1 único experimento** (`next_experiment`) para el siguiente episodio.
- **Diagnóstico real de las 2 métricas madre:**
  - **`viewed_vs_swiped_pct`** evalúa el frame `0–1 s` sin sonido (un gag/valor que no se entiende al instante cae aunque luego retenga bien).
  - **`avd_pct`** evalúa premisa `≤ 5 s`, ritmo y corte seco.
  - *(Referencia propia medida: `test-1.0-mc` `40 s` → `67,8%` / `67%`, `ep02` `31 s` → `69,4%` / **`79%`**, `ep03` `12 s` → `45,7%` / `102%`, `ep04-sift` `105 s` → **`87,3%`** / `74%`.)*
- Medir contra la **mediana de vistas interesadas de los últimos 20 Shorts** (hit = ≥ 3× la mediana), registrar tiempo visto en segundos (`avd_sec`) y revisar conversión de espectadores nuevos a ocasionales/habituales en Studio. Cuando un episodio pega, hacer los **siguientes 5** con el mismo formato y un giro nuevo sin bajar la calidad. No descartar un formato antes de 10 Shorts; si en 20–30 no hay hit real, cambiar la idea/formato. Para diagnosticar techos (`0` / `1K` / `10K` / `30K`), usar `script-track`.
- Cerrar etapa 12 con `powershell -ExecutionPolicy Bypass -File ..\_shared\tools\close-episode.ps1 -EpisodeDir episodes\<ep>`.
