# Análisis de estilo: @kewin.wav (`KEWIN` — Instagram / `ballaliens.com`)

> **Método (2026-12-23):** extracción de URLs públicas desde su portfolio (`ballaliens.com`) + descarga pública vía `yt-dlp` sin cookies (**`5/5` Reels** en `references/02_editorial-collage-rhythm/kewin-wav/raw/`) + **`10` *spritesheets* reales** con `tools/make-ref-sheets.py` (`sheets/analysis.csv`) + medición de actividad visual con `_shared/tools/tempo.py`.
> - **Hojas de cálculo incluidas:** [reels.csv](reels.csv) (`5` filas) · [beats.csv](beats.csv) (`14` beats verificados).

---

## 1. Perfil y muestra medida (`2026-12-23`)

- **Handle / Web:** `@kewin.wav` · `ballaliens.com` (`44.1K` seguidores, trabajos con Spotify Pakistan, SoundCloud, Wisdom Kaye).
- **Stack propio:** **After Effects + Cavalry** (plugins clave vistos en sus tutoriales: *Flex* para grillas elásticas, *Beziyay*, *Pixglyph*, *3D Book*).
- **Loudness medido:** `-14.1` a `-14.8 LUFS`.

| Reel | Tipo | Duración | FPS | Cortes (`>0.18`) | `tempo.py` mediana | `< 1 %` quieto | `≥ 8 %` activo |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Db8OKcPqxB4` (*birdbrain*) | Edit musical / motion | `11.07 s` | `25` | `19` (`103.0/m`) | **`34.2 %`** | **`1.0 %`** | **`90.9 %`** |
| `DZQcbTxKqqF` (*can't get enuff*) | Edit musical / grid | `11.09 s` | `30` | `30` (`162.3/m`) | **`36.6 %`** | `9.1 %` | **`84.8 %`** |
| `DbigtPDKHr5` (*grid_animations*, 44K likes) | Tutorial AE (`Flex`) | `58.03 s` | `25` | `37` (`38.3/m`) | `2.1 %` *(pantalla AE)* | `41.7 %` | `32.7 %` |
| `DcJKxB_Kii1` (*pixel_ascii*, 61K likes) | Tutorial AE (`Pixglyph`) | `30.46 s` | `25` | `31` (`61.1/m`) | `2.1 %` *(pantalla AE)* | `34.1 %` | `35.2 %` |
| `Db3FYkSqjD9` (*3d_book*, 15K likes) | Tutorial AE | `43.63 s` | `25` | `22` (`30.3/m`) | `0.9 %` *(pantalla AE)* | `52.2 %` | `31.5 %` |

---

## 2. Mecánicas transferibles a `agency-video-suite`

1. **Curva exacta medida en su Graph Editor (`DbigtPDKHr5` `00:47.1–00:48.4`):**
   - **`cubic-bezier(0.00, 0.74, 0.00, 0.99)`** — salida ultra-rápida con aterrizaje sedoso sin rebote; prácticamente prima hermana de `AM.ease.expo` (`0.00, 0.80, 0.18, 1.00`), pero con cola todavía más larga.
2. **Grillas elásticas dinámicas (*Flex / CSS Grid animado*, `DZQcbTxKqqF` `00:03.2–00:05.0`, `DbigtPDKHr5` `00:54.4–00:56.8`):**
   - Varias celdas de color sólido + foto real + tipografía comparten una sola retícula; al crecer una columna o fila, las vecinas se comprimen en sincronía exacta.
   - **Implementación directa en HyperFrames:** `display: grid` animando `grid-template-columns` / `grid-template-rows` con GSAP y `cubic-bezier(0.00, 0.74, 0.00, 0.99)`. Rompe inmediatamente la monotonía de «card flotando sobre fondo».
3. **Ritmo tipográfico por palabra + fondo contrastado (`DZQcbTxKqqF` `00:00.0–00:01.8` y `00:05.3–00:06.9`):**
   - Círculos naranja que se multiplican en grilla con una palabra por golpe (`i` → `can't` → `get` → `enuff`), seguido de corte a fondo amarillo plano editorial (`it's`) que estalla sobre video real (`NEVER`).
4. **Collage mixto (foto/video real + vector geométrico + textura táctil, `Db8OKcPqxB4` `00:05.3–00:09.6`):**
   - Alterna ilustración limpia, líneas vectoriales mínimas sobre crema, collage fotográfico real y cortes bruscos a ritmo del beat (`> 100 cuts/min`).

---

## 3. Filtro Anti-Slop (`IMPECCABLE-VIDEO-FLOOR.md`)

- **Qué SÍ adoptar:** grillas elásticas sincronizadas (`CSS Grid` + GSAP), la curva `cubic-bezier(0.00, 0.74, 0.00, 0.99)`, alternancia brutal de escala/soporte (grilla → foto real → plano tipográfico limpio) y energía visual sostenida (`> 25–35 %` en piezas rápidas).
- **Qué NO adoptar tal cual en B2B/SaaS:** densidad de `100–160 cuts/min` ni estética collage caótica/Y2K en demos comerciales que necesitan lectura pausada; tomar **su física de grilla, ritmo y mezcla de material real**, manteniéndolo limpio dentro de las 2 fuentes y 3 colores de la marca.
