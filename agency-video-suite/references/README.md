# Referencias Visuales (`references/`) — Estructura Agéntica v2

Base visual real medida usada para validar `motion-kit` v4, EffectCraft, FilmCraft y tokens de [`.agents/skills/agency-style-sales/SKILL.md`](../.agents/skills/agency-style-sales/SKILL.md) (cumpliendo [`../../_shared/IMPECCABLE-VIDEO-FLOOR.md`](../../_shared/IMPECCABLE-VIDEO-FLOOR.md)).

> **Entrada rápida para agentes (Claude Code y Antigravity):** lee primero [`INDEX.json`](INDEX.json) para filtrar los **`12` creadores / `46` videos / `92` *spritesheets*** por categoría, `fps` o etiquetas `use_when` en una sola lectura, sin recorrer carpetas a ciegas.

---

## Estructura de carpetas (por intención creativa)

```text
references/
├── README.md                          # Este mapa
├── INDEX.json                         # Índice machine-readable (1 lectura = todo el catálogo)
├── agency-animation-patterns.md       # Patrones ejecutables (M1–M12, U1–U9, C1–C7, cinetic §5)
├── thumbnails/                        # Miniaturas YouTube (refs.csv + imágenes locales)
├── 01_ui-motion-60fps/                # UI motion puro, SaaS launches, 60 fps, 0–3 cortes, dispositivos 3D
├── 02_editorial-collage-rhythm/       # Grillas elásticas, collage táctil, ritmo musical y archivo CC0
└── 03_commercial-story-scripts/       # Guiones comerciales ES, hooks B2B, formatos y CTAs
```

Cada creador es un **paquete autocontenido**:
- `STYLE.md` — análisis de estilo, mecánicas y filtro Anti-Slop.
- `reels.csv` (o `videos.csv`) y `beats.csv` — inventario y desglose por beat (versionados en git).
- `sheets/` — `analysis.csv` (versionado) + `<rank>_<slug>_<fps>fps_full-sheet.jpg` y `_intro-1fps.jpg` (solo local).
- `raw/` — `<rank>_<slug>_<fps>fps.mp4` (solo local, en `.gitignore`).

---

## Catálogo (`12` creadores · `46` videos · `92` *spritesheets* reales)

### `01_ui-motion-60fps/` — UI Motion, SaaS Launches & 3D Product

| Creador | Guía y datos | Videos / Sheets | Specs y foco principal |
| :--- | :--- | :--- | :--- |
| **`@bezier_lab`** | [STYLE.md](01_ui-motion-60fps/bezier-lab/STYLE.md) · [reels.csv](01_ui-motion-60fps/bezier-lab/reels.csv) · [beats.csv](01_ui-motion-60fps/bezier-lab/beats.csv) | `9` videos / `18` sheets | `60 fps` en 7/9 · `0–14` cuts · `-14.1/-14.2 LUFS` · ElevenLabs, Vercel rollback, SUNO |
| **`@eth.motion`** | [STYLE.md](01_ui-motion-60fps/ethmotion/STYLE.md) · [reels.csv](01_ui-motion-60fps/ethmotion/reels.csv) · [beats.csv](01_ui-motion-60fps/ethmotion/beats.csv) | `7` videos / `14` sheets | `60 fps` en top 3 · `0–7` cuts · `-14.1/-15.1 LUFS` · Apple light UI, Clyro, ethkit, Airbnb |
| **`@itswylvo`** | [STYLE.md](01_ui-motion-60fps/itswylvo/STYLE.md) · [reels.csv](01_ui-motion-60fps/itswylvo/reels.csv) · [beats.csv](01_ui-motion-60fps/itswylvo/beats.csv) | `9` videos / `18` sheets | `60 fps` en top · `tempo 17–23 %` · Meta-breakdown (`34.4×`), Tapstitch macro, TwelveLabs |
| **`@illdari`** | [STYLE.md](01_ui-motion-60fps/illdari/STYLE.md) · [reels.csv](01_ui-motion-60fps/illdari/reels.csv) · [beats.csv](01_ui-motion-60fps/illdari/beats.csv) | `3` videos / `6` sheets | `60 fps` en Strava AI (`tempo 17.1 %`) · Mapa 3D + iPhone 3D flip + Spotify globo 3D |
| **`@dnyxstudioss`** | [STYLE.md](01_ui-motion-60fps/dnyxstudioss/STYLE.md) · [beats.csv](01_ui-motion-60fps/dnyxstudioss/beats.csv) | `1` video / `2` sheets | `18.09 s` · `3:2` @ `24 fps` · `5` cuts · `-14.0 LUFS` · Sidechime prompt → odómetro → loop |
| **`@tempolabb`** | [STYLE.md](01_ui-motion-60fps/tempolab/STYLE.md) · [videos.csv](01_ui-motion-60fps/tempolab/videos.csv) · [beats.csv](01_ui-motion-60fps/tempolab/beats.csv) | `⏳ Pendiente MP4` *(19 thumbs)* | Curva `AM.ease.expo`, *stepped box*, *blur words*, *trim connectors* |

### `02_editorial-collage-rhythm/` — Grillas Elásticas, Collage & Archivo

| Creador | Guía y datos | Videos / Sheets | Specs y foco principal |
| :--- | :--- | :--- | :--- |
| **`@kewin.wav`** | [STYLE.md](02_editorial-collage-rhythm/kewin-wav/STYLE.md) · [reels.csv](02_editorial-collage-rhythm/kewin-wav/reels.csv) · [beats.csv](02_editorial-collage-rhythm/kewin-wav/beats.csv) | `5` videos / `10` sheets | `tempo 34–37 %` en edits · Grillas elásticas (`0.00, 0.74, 0.00, 0.99`), collage, pixel/ASCII |
| **`@ahmed_fx3000`** | [STYLE.md](02_editorial-collage-rhythm/ahmed-fx3000/STYLE.md) · [beats.csv](02_editorial-collage-rhythm/ahmed-fx3000/beats.csv) | `1` video / `2` sheets | `26.19 s` · `29.97 fps` · `74` cuts (`169.5/m`) · Cosmos editorial, match-cut tipográfico |
| **`@keremgok.ai`** | [STYLE.md](02_editorial-collage-rhythm/archival-collage/STYLE.md) · [reels.csv](02_editorial-collage-rhythm/archival-collage/reels.csv) · [beats.csv](02_editorial-collage-rhythm/archival-collage/beats.csv) | `1` video / `2` sheets | `26.33 s` · `24 fps` · `60` cuts (`84 BPM`) · Archivo CC0 + *grade* unificado + prompt real |

### `03_commercial-story-scripts/` — Guiones B2B, Hooks y CTAs

| Creador | Guía y datos | Videos / Sheets | Specs y foco principal |
| :--- | :--- | :--- | :--- |
| **`@tryholo.ai`** | [STYLE.md](03_commercial-story-scripts/tryholo/STYLE.md) · [reels.csv](03_commercial-story-scripts/tryholo/reels.csv) · [beats.csv](03_commercial-story-scripts/tryholo/beats.csv) | `6` videos / `12` sheets | `9.8–60.2 s` · `25–30 fps` · Dolor → negro → UI limpia + CTA por comentario (`40–92 %`) |
| **`@mateo.dibenedetto`** | [STYLE.md](03_commercial-story-scripts/mateo-dibenedetto/STYLE.md) · [beats.csv](03_commercial-story-scripts/mateo-dibenedetto/beats.csv) | `1` video / `2` sheets | `96.25 s` · `9:16` @ `24 fps` · `~257 pal/min` · Estructura narrativa ES de 5 pasos |
| **`@olisandrosalvatierra`** | [STYLE.md](03_commercial-story-scripts/olisandrosalvatierra/STYLE.md) · [reels.csv](03_commercial-story-scripts/olisandrosalvatierra/reels.csv) · [beats.csv](03_commercial-story-scripts/olisandrosalvatierra/beats.csv) | `3` videos / `6` sheets | `55.6–110.0 s` · `9:16` @ `30 fps` · `-14.1 LUFS` · Monocromo 2D/3D, dirección creativa IA sin cara de IA y sincronía video↔música |

---

## Convención de nombres y regeneración de *sheets*

- **Videos (`raw/`):** `<rank>_<slug-descriptivo>_<fps>fps.mp4` (ej. `01_strava-map-3d-phone-ai_60fps.mp4`). Nunca dejar IDs crudos tipo `DhNAEwFBMjN.mp4`.
- **Sheets (`sheets/`):** `<mismo-stem>_full-sheet.jpg` y `<mismo-stem>_intro-1fps.jpg` + `analysis.csv` (conservando la columna `source_id` original).
- **Regenerar sheets de cualquier creador:**

```powershell
python .\tools\make-ref-sheets.py .\references\01_ui-motion-60fps\tempolab\raw --out .\references\01_ui-motion-60fps\tempolab\sheets
```

Los videos crudos (`raw/`), *spritesheets* (`sheets/*.jpg`) y miniaturas de terceros son solo referencia local, están en `.gitignore` y no se copian a plantillas ni exports.

## Hooks propios y descomposición conceptual (otros nichos)

- **[hooks-swipe.md](hooks-swipe.md):** registro vivo de hooks propios medidos desde `episodes/retention-tracker.csv`.
- **Al añadir un referente de otro nicho** (no solo forma/FPS/LUFS), anota por qué funcionó su concepto en 5 campos:
  `| Referente | Concepto en 1 frase | Objetivo | Progresión | Incertidumbre | Payoff |`
