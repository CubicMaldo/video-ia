# Análisis de estilo y prompt: `DhRL-YhIGaS` (`@keremgok.ai` — Collage de Archivo con IA)

> **Método (2026-12-23):** descarga pública vía `yt-dlp` sin cookies (`references/02_editorial-collage-rhythm/archival-collage/raw/DhRL-YhIGaS.mp4`) + **`2` *spritesheets* reales** con `tools/make-ref-sheets.py` + medición `tempo.py` + inspección cuadro a cuadro (incluyendo el tramo `10.11–18.68 s` omitido en el comentario del creador) + análisis del prompt real usado en Claude Code (`Opus 5.6`).
> - **Hojas de cálculo incluidas:** [reels.csv](reels.csv) · [beats.csv](beats.csv).

---

## 1. Specs reales medidas (`2026-12-23`)

| Campo | Dato medido |
| :--- | :--- |
| Reel / creador | `https://www.instagram.com/reel/DhRL-YhIGaS/` · `@keremgok.ai` (`Kerem Gök`, `8,289` likes) |
| Exportado IG / render original | `1080×1920` (16:9 letterbox centrado; prompt original en `3840×2160` 16:9) · **`24 fps`** · **`26.33 s`** |
| Cortes (`scene > 0.18`) | **`60` cortes (`136.7/min`)** |
| Loudness | **`-14.0 LUFS`** |
| `tempo.py` (`--tail 0.8`) | Mediana **`27.9 %`** *(sobre el lienzo 9:16 completo; dentro de la franja 16:9 equivale a ~`90 %` de actividad)* · `< 1 %` quieto solo `2.8 %` · `≥ 8 %` activo `96.1 %`. `tempo.py` aisló exactamente `18.7–20.1 s` (*Silence*, `6.5 %`) como el único respiro intencional. |

---

## 2. Tramo `10.11–18.68 s` reconstruido desde el video real (omitido en el prompt público)

El creador omitió los compases 4–6 al pegar el prompt; de los cuadros reales se observa:
- **`10.11–12.97 s` (Anatomía y Voltaje — carmesí/violeta):** árbol vascular rojo (`10.0`), esqueleto sobre rojo (`10.4`), mano en rayos X violeta (`10.5`), relámpago púrpura (`11.0`), microscopia/radiolario con aberración cromática (`11.5`), busto esculpido en relieve de líneas (`12.0`), eclipse e iris radial (`12.5`).
- **`12.97–15.83 s` (Archivo, Cine y Fuego — rojo/oro + banda óptica sonora):** pista óptica de onda sonora corriendo en el borde izquierdo/derecho (`13.0–15.5`), nube de puntos (`13.1`), formaciones aéreas y bandera de archivo en rojo intenso (`13.0–13.5`), disco fenaquistiscopio naranja (`14.5`), monumento ardiendo y grabados en rojo (`14.2–15.5`).
- **`15.83–18.68 s` (Cataclismo — cobalto/fuego/duotono rojo):** *La gran ola* de Hokusai (`16.0`), bola de fuego y hongo nuclear (`16.5–17.0`), incendio clásico estilo Turner (`17.5`), *El grito* de Munch en duotono rojo/negro (`18.0`) → corte a **`18.68 s` Silencio** (*La isla de los muertos* rompiéndose en nube de puntos 3D).

---

## 3. Por qué funcionó tan bien este prompt en Claude Code (anatomía transferible)

Lo que separa este prompt de un encargo vago que devuelve «cajas HTML planas»:

1. **Presupuesto de calidad offline explícito:** *"This is an offline render: take as long as each frame needs"* + *"Don't replace the archive with simple drawn shapes"*. Bloquea al agente para que no tome atajos con `div`/SVG básicos.
2. **Material real con fuentes CC0 / Dominio Público + `sources.csv`:** nombra explícitamente **7 archivos reales** (*Wikimedia Commons, Internet Archive, NASA, The Met, Rijksmuseum, Library of Congress, Biodiversity Heritage Library*) y exige `sources.csv` (`title, author, link, licence`). Además manda dar vida a toda foto fija (capas de profundidad, paralaje, fuego/agua/partículas).
3. **Grilla musical exacta por compás + mundo de color por compás:** en vez de decir «buen ritmo», fija **`84 BPM`**, pulso de semicorchea (`0.1786 s`), timestamps exactos de cada compás (`1.54`, `4.40`, `7.25`…) y un **color world** distinto por bloque, contrastando ráfagas de `1–4` frames contra **1 sola pausa larga** (`18.68–20.04 s`).
4. **Rima visual obligatoria en cada corte:** *"Every cut must have a reason the viewer can feel: same silhouette, same centre, same direction of movement, or same colour."* Eso hace que `136.7 cuts/min` se sienta hipnótico en vez de caótico.
5. **Acabado unificado (*One Film Print*):** todas las fuentes heterogéneas pasan por **un mismo grade** (negros consistentes, saturación controlada, bloom/halation sutil en luces, grano 35 mm, zoom/motion blur en movimientos rápidos) y **reglas negativas tajantes** (*"No logos, no corner labels, no HUD decoration beyond what is listed"*).

---

## 4. Mecánicas transferibles a `agency-video-suite` (con filtro Anti-Slop B2B)

- **Sí adoptar directamente:**
  1. **Tipografía *knockout* con video dentro (`20.04–21.50 s`, `M10`):** una palabra enorme a ancho completo cuyas letras actúan como máscara sobre metraje/UI real en movimiento cambiando al pulso. Altísimo impacto en hooks de 1,5 s para lanzamientos SaaS o agencia.
  2. **Marca dibujada a mano cruzando varios cortes (`02.5 s` círculo rojo / `05.5 s` flecha roja, `M11`):** un trazo orgánico (Rough.js / EffectCraft) que se dibuja continuo mientras las capturas o escenas cambian debajo. Ideal para auditorías web.
  3. **Sujeto anclado al centro con fondos ciclando (`21.5–22.9 s`, `M12`) + *Unified Finish*:** bloquear un elemento héroe (dispositivo, logo o interfaz) exactamente en el centro mientras cambian escenarios/casos de uso detrás cada 4–8 frames, pasando todo por el mismo color grade y grano sutil.
  4. **Brief por compases + *sources.csv* CC0:** usar la estructura de prompt (*Format → Idea/Visual Rhyme → Material + `sources.csv` → BPM/Bar Grid → Shot Plan → Unified Finish + Negative Rules*) para cualquier pieza cinematográfica o lanzamiento.
- **No copiar a ciegas en B2B/SaaS:**
  - Evitar flashes blancos estroboscópicos repetidos, cortes de `1–2` frames sobre pantallas que un cliente necesita leer y duotonos saturados extremos que rompan la identidad del cliente o el contraste WCAG.
