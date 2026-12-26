# Análisis de estilo: @bezier_lab (`Bezier | Motion` — Instagram)

> **Método (2026-12-22):** inspección en navegador + descarga pública vía `yt-dlp` sin cookies (**`9/9` Reels**, `57.9 MB` en `references/01_ui-motion-60fps/bezier-lab/raw/`) + **`18` *spritesheets* reales** con `tools/make-ref-sheets.py` (`sheets/*_full-sheet.jpg`, `*_intro-1fps.jpg`, `analysis.csv`).
> - **Hojas de cálculo incluidas:** [reels.csv](reels.csv) (`9` filas) · [beats.csv](beats.csv) (`33` beats).
> - **Mediciones reales (`analysis.csv`):** **`60 fps`** en `7/9` (`1916×1078`); `ElevenLabs` **`20.01 s`** (`0` cortes duros, `-14.2 LUFS`) · `SUNO` **`25.75 s`** (`0` cortes, `-14.2 LUFS`) · `Shazam` **`19.62 s`** (`1` corte, `-14.1 LUFS`) · `Higgsfield` **`36.50 s`** (`8` cuts / `13.2/min`, `-14.1 LUFS`) · `Vercel` **`14.07 s`** (`2` cuts / `8.5/min`, `-14.1 LUFS`) · `Mirelo` **`37.22 s`** · `AirPods Pro 3` **`20.01 s`** · `Air Max 90` **`18.18 s`** · `Monster` **`17.93 s`** (`14` cuts / `46.8/min`).
> - **Hallazgos extra detectados en los *spritesheets*:** `Vercel` muestra literalmente el chip **`¿Un poquito más grande?`** (`0:00.391`) y sube `96 px` → **`960 px`**; `ElevenLabs` añade **`Plus près.`** (`Français`), **`もっと近く`** (`日本語`), **`Hear it` + waveform** (`0:15.5`) y cierra con `II` (`0:17.2`).
> - **Límite:** audio medido, no escuchado de oído.

---

## 1. El perfil en cifras (`2026-12-22`)

| Campo | Dato observado |
| :--- | :--- |
| Nombre / handle | `Bezier \| Motion` · `@bezier_lab` (no verificado) |
| Categoría | `Producto/servicio` |
| Seguidores / siguiendo | **`677` seguidores** · `1` seguido |
| Publicaciones | `9` (todas Reels, publicadas entre `16–22 dic 2026` — cadencia diaria) |
| Bio literal | `DM to work/DM para trabajar` *(bilingüe ES/EN)* |
| Enlaces / highlights | Ninguno |
| Formato | Spec ads `16:9` en *letterbox* limpio sobre negro dentro del player `9:16` |

### 1.1 Inventario completo (`9` Reels — ver [reels.csv](reels.csv))

| # | Reel / spec ad | Vistas | Múltiplo vs. subs (`677`) | Likes | Shares | Fecha |
| :- | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | [ElevenLabs](https://www.instagram.com/bezier_lab/reel/DhJQ7SluHDH/) | **`177,000`** | **`261.4×`** | `6,453` (`3.65%`) | `1,925` (`1.09%`) | `2026-12-19` |
| 2 | [SUNO](https://www.instagram.com/bezier_lab/reel/DhLA2TzuNQP/) | `21,400` | `31.6×` | `736` (`3.44%`) | `189` (`0.88%`) | `2026-12-20` |
| 3 | [Shazam](https://www.instagram.com/bezier_lab/reel/DhL4fiQuxwG/) | `11,900` | `17.6×` | `473` (`3.97%`) | `95` (`0.80%`) | `2026-12-20` |
| 4 | [Higgsfield × Bézier](https://www.instagram.com/bezier_lab/reel/DhNnA2aucs2/) | `4,252` | `6.3×` | `157` (`3.69%`) | `26` (`0.61%`) | `2026-12-21` |
| 5 | [Air Max 90](https://www.instagram.com/bezier_lab/reel/DhFv44QOH4E/) | `2,064` | `3.0×` | — | — | — |
| 6 | [Vercel](https://www.instagram.com/bezier_lab/reel/DhEaugluVPk/) | `2,055` | `3.0×` | `40` (`1.95%`) | `7` (`0.34%`) | `2026-12-17/18` |
| 7 | [AirPods Pro 3](https://www.instagram.com/bezier_lab/reel/DhBT1ilOB8S/) | `1,693` | `2.5×` | — | — | — |
| 8 | [Monster Energy](https://www.instagram.com/bezier_lab/reel/DhDMEzzIK74/) | `1,576` | `2.3×` | — | — | — |
| 9 | [Mirelo](https://www.instagram.com/bezier_lab/reel/DhQb8GBOPmi/) | `290` | `0.4×` | — | — | ~2026-12-22 |

**Lectura clave:** `677` seguidores, **`177 K` vistas en 2 días (`261×`!)** y **`1,925` *shares***. El patrón ganador: **loops ultra-cortos de `12–14 s` con `6–8` beats (`1.5–2.0 s` por beat)**, micro-copy de `1–3` palabras, inversiones instantáneas blanco ↔ negro y un **objeto/puntuación héroe** que guía la mirada entre escenas.

---

## 2. Mecánicas de firma reutilizables en `agency-kit` (`HyperFrames`)

| Mecánica | Reel / tramo | Cómo funciona | Aplicación directa a `agency-video-suite` |
| :--- | :--- | :--- | :--- |
| **Inversión instantánea blanco ↔ negro** | `ElevenLabs` `0:00–0:02.8` | `Wait.` → `Slower.` (blanco/negro) → corte seco `Closer.` (negro/blanco). | Reinicio de atención gratis sin transiciones recargadas (compatible con `.k-stage` / `.k-stage--light`). |
| **Puntuación como objeto héroe** | `ElevenLabs` `0:04.5–0:12` · `SUNO` `0:00–0:02` · `Shazam` `0:00–0:02` | Punto final `.` o cursor `\|` se vuelve esfera de acento / onda sonora (`Type it\|` → waveform; `[whispers]` → `[curious]` → `GO!`). | **Firma brutal para agencia:** usar un único punto/cuadrado `var(--k-signal)` que muta de cursor a marcador/waveform entre beats (`IMPECCABLE`: *1 momento firma > 10 efectos sueltos*). |
| **Tags de voz + mini-waveform inline** | `ElevenLabs` `0:04.5–0:08.5` | `[whispers]`, `[curious]`, `[shouts]` flanqueados por onda de audio minimalista. | Perfecto para vender **agentes de voz IA** (`Agencia_IA_Planes_HUB`). |
| **Máscara tipográfica (`O` / triángulo) + pill de escala** | `Vercel` `0:00–0:05`, `0:10.5–0:13.5` | Triángulo revela foto nítida → pill `96 \| px` editable → zoom al hueco de la `O` → wipe de vuelta al triángulo monocromo. | **Gold standard** para vender **diseño web** (`agency-screen-demo`): literalmente muestra tipografía y maquetación viva en 5 s. |
| **Card técnica + timeline de *ticks* + estado `✓ Restored`** | `Vercel` `0:05–0:10.5` | Card `Production Deployment` → cursor pulsa `↺ Instant Rollback` → carrusel oscuro sobre regla de ticks (`04:05:26`) → flip a `✓ Restored` → web limpia a pantalla completa. | **Encaja 1:1 con `.k-ruler-top` / `kit.css`** y sirve para auditorías *antes → restauración → después*. |
| **Stems aislados / DAW minimalista** | `SUNO` `0:07.5–0:11.5` | 4 pistas etiquetadas con botón `S` (solo) → aísla la onda protagonista mientras atenúa las demás en gris. | Explicar qué módulo falla en una web o embudo (apagar ruido, resaltar la pieza clave). |
| **Encuadre `16:9` en *letterbox* sobre negro** | Todos (`9/9`) | Preserva proporciones amplias de UI de escritorio sin aplastar en `9:16` *(usar con criterio: `IMPECCABLE` prioriza diseño vertical nativo para Shorts, pero el letterbox sirve para showcases de web/desktop)*. | Opcional solo en *spec ads* de SaaS de escritorio. |

---

## 3. Filtro Anti-Slop (`IMPECCABLE-VIDEO-FLOOR.md`)

### Qué **SÍ** adoptar
- **Ritmo quirúrgico de `12–14 s` (`1.5–2.0 s` por beat)** y micro-copy de `1–3` palabras (`Wait.`, `Slower.`, `Type it`, `Still`).
- **Unidad cromática:** blanco `#FFFFFF` + negro `#000000` + **1 solo acento** fuerte por video (muy cercano a `#202326` / `#EFF1F3` / `#E0401F` de `test-01`!).
- **Regla de ticks, líneas hairline `1 px`, UI abstraída limpia** (nunca capturas sucias saturadas) y **cursor guiando cada clic**.
- **Máscaras geométricas / tipográficas reales** (`Vercel`) y **un solo elemento puente** entre beats (la puntuación/cursor).

### Qué **NO** adoptar / adaptar
- **Morados/magentas/violetas y ondas glossy** (`Shazam` op-art púrpura, `SUNO` cintas violeta/magenta): descartar por regla global Anti-Slop (*evita siempre los gradientes violetas y los bordes con brillo*).
- **Glows intensos radiales / esferas luminosas offset 0** (`ElevenLabs` `GO!` con explosión naranja radial, `Higgsfield` luna brillante): sustituir por color plano / cambio de polaridad seco.
- **No abusar del `letterbox 16:9` en Shorts educativos B2B:** cuando el video va a dueños de PYME en móvil, recomponer en `9:16` nativo (como `test-01`).
- **Fuentes genéricas `Inter`/`SF Pro`:** conservar display con carácter (`Bricolage Grotesque` u otra OFL con personalidad) + mono solo en datos/timelines reales (`JetBrains Mono`).

---

## 4. Para generar los *contact sheets / spritesheets* reales
Coloca los MP4 en `references/01_ui-motion-60fps/bezier-lab/raw/` y ejecuta:

```powershell
python .\tools\make-ref-sheets.py .\references\_raw\bezier_lab --out .\references\bezier_lab\sheets --tiles 36 --intro-sec 14
```
