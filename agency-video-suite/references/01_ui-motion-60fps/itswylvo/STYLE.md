# Análisis de estilo: @itswylvo (`Wylvo Motion` — Instagram)

> **Método (2026-12-22):** inspección del perfil y los `9` Reels en navegador + descarga pública vía `yt-dlp` sin cookies (**`9/9` Reels** en `references/01_ui-motion-60fps/itswylvo/raw/`) + **`18` *spritesheets* reales** con `tools/make-ref-sheets.py` (`sheets/*_full-sheet.jpg`, `*_intro-1fps.jpg`, `analysis.csv`).
> - **Hojas de cálculo incluidas:** [reels.csv](reels.csv) (`9` filas) · [beats.csv](beats.csv) (`32` beats verificados sobre los `6` *full-sheets*).
> - **Límite:** audio medido (`-14.0` a `-14.1 LUFS`), no escuchado de oído.

---

## 1. El perfil en cifras (`2026-12-22`)

| Campo | Dato observado |
| :--- | :--- |
| Nombre / handle | `Wylvo Motion` · `@itswylvo` (no verificado) |
| Seguidores / siguiendo | **`781` seguidores** · `26` seguidos |
| Publicaciones | `9` (todas Reels, publicadas entre `20–22 dic 2026` — formato reto *"Day X making motion design for brands until they hire me"*) |
| Bio literal | `I make launch videos and product films` / `Open for collabs` |
| Web | `itswylvo.com` |

### 1.1 Inventario completo (`9/9` Reels medidos — ver [reels.csv](reels.csv))

| # | Reel / formato | Duración | FPS | Cortes (`>0.18`) | Vistas | Múltiplo (`781`) | Likes (`%`) | Shares (`%`) |
| :- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | [Shazam breakdown](https://www.instagram.com/itswylvo/reel/DhNAEwFBMjN/) | `14.31 s` | `60` | `0` | **`98,600`** | **`126.2×`** | `4,723` (`4.79%`) | `746` (`0.76%`) |
| 2 | [General Translation `"Hello, world"`](https://www.instagram.com/itswylvo/reel/DhQeWEshOAv/) | `29.03 s` | `30` | `19` (`39.3/m`) | **`89,200`** *(6 h)* | **`114.2×`** | `3,936` (`4.41%`) | `274` (`0.31%`) |
| 3 | [Tapstitch spec ad](https://www.instagram.com/itswylvo/reel/DhLfa1uBRmJ/) | `28.01 s` | `60` | `7` (`15.0/m`) | **`58,100`** | **`74.4×`** | `1,469` (`2.53%`) | **`735` (`1.27%`)** |
| 4 | [TwelveLabs `"Liftoff"`](https://www.instagram.com/itswylvo/reel/DhN_kUyhU9I/) | `25.43 s` | `24` | `25` (`59.0/m`) | `16,200` | `20.7×` | `766` (`4.73%`) | `179` (`1.10%`) |
| 5 | [ChatGPT breakdown](https://www.instagram.com/itswylvo/reel/DhPbzqhhFd4/) | `27.90 s` | `60` | `1` (`2.2/m`) | `3,684` | `4.7×` | `99` (`2.69%`) | `19` (`0.52%`) |
| 6 | [Shazam spec ad](https://www.instagram.com/itswylvo/reel/DhGk-VGhAR2/) | `14.31 s` | `30` | `3` (`12.6/m`) | `2,869` | `3.7×` | — | — |
| 7 | [Dub Links breakdown](https://www.instagram.com/itswylvo/reel/DhKmjcThaGS/) | `26.01 s` | `30` | `1` (`2.3/m`) | `2,326` | `3.0×` | `45` (`1.93%`) | `9` (`0.39%`) |
| 8 | [ChatGPT spec ad](https://www.instagram.com/itswylvo/reel/DhDfTFCBiuI/) | `27.90 s` | `30` | `2` (`4.3/m`) | `1,914` | `2.5×` | — | — |
| 9 | [Dub Links spec ad](https://www.instagram.com/itswylvo/reel/DhFO8VWhcWL/) | `26.01 s` | `30` | `13` (`30.0/m`) | `1,802` | `2.3×` | — | — |

**Hallazgo enorme de distribución:** el **mismo video** de Shazam (`14.31 s`) sacó **`2,869` vistas** como *spec ad* suelto (`DhGk-VGhAR2`), y **`98,600` vistas (`34.4×` más!)** al empaquetarlo como **meta-breakdown** (`DhNAEwFBMjN`: marco blanco + barra inferior de capítulos + guías vectoriales/bezier visibles a `60 fps`). En `ChatGPT` (`1.9 K → 3.7 K`) y `Dub Links` (`1.8 K → 2.3 K`) el breakdown también supera siempre al video limpio.

---

## 2. Mecánicas clave para `agency-video-suite` (`HyperFrames`)

1. **Meta-scrubber narrativo al pie (formato estrella para agencia):**
   - `Shazam` (`DhNAEwFBMjN`): `Hook | Action | Product demo | Search | Match | Payoff | Brand recall`
   - `Dub Links` (`DhKmjcThaGS`): `Hook | Product demo | Feature | Use cases | Benefit | Proof | Payoff | Call to action`
   - `ChatGPT` (`DhPbzqhhFd4`): `Hook | Feature | Prompt | Analysis | Product demo | Follow-up | Variation | Payoff | Brand recall`
   - **Aplicación directa:** encaja exacto con `.k-seg` / `.k-ruler-top` de `kit.css` para explicar **auditorías o rediseños web** (*Diagnóstico → Error 1 → Error 2 → Fix → Resultado*).
2. **Prueba técnica en vivo (`General Translation`, `89.2 K` en 6 h):**
   - Código real (`"hello, world"`) → dato de fricción (`// Fewer than 1 in 5 people speak English`) → glifos rotos → transformación en **6 idiomas + RTL en vivo** → tags `Save $20` / `Ahorra $20` / `立省 $20` (`<T context="price_tag">`).
3. **Historia de producto + macro físico (`Tapstitch`, `58.1 K`, `1.27%` shares):**
   - Pregunta gancho (`"Would you [buy] 100 hoodies before you've even sold 1?"`) → UI real de personalización → **toma macro real de bordado** → fotos reales → `Publish to Shopify` → toast `New order` → caja real saliendo por banda transportadora → `Start with one.`. Plantilla lista para **e-commerce y clientes físicos**.
4. **Objeto físico con datos (`Dub Links`):**
   - Cinta 3D monocroma con string real `events/live/tickets?utm_source=poster` → formulario `Short link` + toggle `Conversion Tracking` → QR impreso en póster/vinilo → **`Track every click.` → `Track every sale.`** → dashboard `$5,406.00` (en nuestros videos, solo cifras en `facts.md`).
5. **Búsqueda visual con lupa y countdown (`TwelveLabs`, `16.2 K`):**
   - `Watch closely.` → `Did you catch the [rocket?]` → `99,796 frames` → lupa barriendo archivo → prompt `Apollo 11 lifting off →` → **`3 / 2 / 1`** detrás del cohete → `Find what you missed.`.

---

## 3. Filtro Anti-Slop (`IMPECCABLE-VIDEO-FLOOR.md`)
- **Qué SÍ adoptar:**
  - **Loudness impecable:** todos sus 9 Reels salen entre `-14.0` y `-14.1 LUFS` (idéntico a `_shared/WORKFLOW.md`).
  - **Meta-scrubber de capítulos + bounding boxes sutiles** (encaja nativamente con `agency-kit` redlines).
  - **Alternar UI nítida con material físico real** (bordado en Tapstitch, póster impreso en Dub Links, archivo real NASA en TwelveLabs).
  - **60 fps** en demos puras de UI motion sin cortes duros (`Shazam`, `Tapstitch`, `ChatGPT`).
- **Qué NO adoptar / adaptar:**
  - **Azules brillantes/glows en `Shazam` y violetas/morados en `TwelveLabs` / `Dub Links` / `ChatGPT` (`Persistent`):** sustituir por paleta fija sin gradientes violeta ni glows offset 0.
  - **No mostrar `bounding boxes` si distraen en un video de venta B2B final:** el meta-breakdown funciona excelente para **atraer clientes/autoridad en redes**, no como landing demo final para una clínica/hotel.
  - **Erratas en captions:** `"untill"` en `DhQeWEshOAv` y `DhN_kUyhU9I` — cuidar copy siempre con `humanizer`.
