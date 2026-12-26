# Análisis de estilo: @tryholo.ai (`Holo` — Instagram)

> **Método (2026-12-22):** inspección en navegador + descarga pública vía `yt-dlp` sin cookies (**`6` Reels clave**, `41.1 MB` en `references/03_commercial-story-scripts/tryholo/raw/`) + **`12` *spritesheets* reales** con `tools/make-ref-sheets.py` (`sheets/*_full-sheet.jpg`, `*_intro-1fps.jpg`, `analysis.csv`).
> - **Hojas de cálculo incluidas:** [reels.csv](reels.csv) (`27` Reels) · [beats.csv](beats.csv) (`20` beats).
> - **Mediciones reales (`analysis.csv`):** `Deq1nUPMqtr` **`44.63 s`** (`11` cuts / `14.8/min`, `-14.1 LUFS`) · `Degd5KSCgf4` **`45.72 s`** (`20` cuts / `26.2/min`, `-14.1 LUFS`) · `DeKJb4Es93r` **`35.56 s`** (`1080×1920`, `36` cuts / `60.7/min`, `-14.2 LUFS`) · `DfereUMhhHk` **`9.83 s`** (`1` cut, `-14.1 LUFS`) · `DfjdYOcMB8d` **`18.60 s`** (`4` cuts / `12.9/min`, `-14.3 LUFS`) · `DhA2Qn2AQVH` (`EP.03`) **`60.25 s`** (`1080×1920`, `50` cuts / `49.8/min`, `-14.1 LUFS`).
> - **Hallazgo extra detectado en *spritesheet* (`DfjdYOcMB8d`):** tras el prompt **`+ Improve my SEO and social presence`** (`0:11.8`), el calendario se llena con posts reales (`0:12.9–0:13.4`) → **`Less clicking`** (`0:13.9`) → **`More [mascota en silla de playa]`** (`0:15.0`) → `holo` (`0:16.5–0:18.1`).
> - **Límite:** audio medido, no escuchado de oído.

---

## 1. El perfil en cifras (`2026-12-22`)

| Campo | Dato observado |
| :--- | :--- |
| Marca / handle | `Holo` · `@tryholo.ai` (verificado, categoría `Software`) |
| Seguidores / siguiendo | `81,544` seguidores · `27` seguidos |
| Publicaciones | `91` (`27` Reels cargados en la pestaña Reels) |
| Bio | `More time for what really matters. ⚡️Marketing on autopilot, powered by AI.` |
| Web | `tryholo.ai` |
| Highlights | `rewards`, `questions`, `meet me`, `surprise` |

### 1.1 Patrones de alcance (27 Reels — ver [reels.csv](reels.csv))

| Grupo | n | Rango de vistas | Lectura |
| :--- | :-: | :--- | :--- |
| **Lanzamientos / valor / demo SaaS (oct–nov 2026)** | 19 | `10.2 K – 272 K` | Los picos (`272 K`, `35.5 K`, `19 K`, `18.5 K`, `17.9 K`) combinan **gancho de negocio claro** + **mascota/identidad fija** + **contraste de pantallas** + **CTA de comentario**. |
| **Serie numerada `EP. 01 – EP. 05` (dic 2026)** | 5 | `1.9 K – 12.9 K` | Buena arquitectura de serie (`Holo Makeover EP. 03` = `12.9 K`, `What now? EP. 02` = `10.3 K`); menos alcance en `Behind the scenes EP. 04` (`6.4 K`) y `Xmas Party EP. 05` (`2 K`, estacional). |
| **Eventos / lifestyle sin gancho de producto** | 3 | `6.0 K – 7.8 K` | Selfie de evento (`7.8 K`), conferencia (`6.0 K`), nails makeover (`6.7 K`), ramen bar (`7.0 K`). |

### 1.2 Enganche por CTA de comentario (hallazgo comercial clave)
- `Deq1nUPMqtr` (`272 K`): `9,491` likes, **`714` comentarios**, `4,097` shares → CTA: *"tag your brand in the comments. we'll show you what your ads could look like with Holo."*
- `Degd5KSCgf4` (`35.5 K`): `293` likes, **`122` comentarios** (`41.6%` comment/like), `213` shares → CTA: *"comment `AUTO` to get unlimited credits for the first 24 hours."*
- `DfjdYOcMB8d` (`13.7 K`): `99` likes, **`91` comentarios** (`91.9%` comment/like), `29` shares → CTA: *"tag a brand & get a preview of your monthly marketing calendar."*

*(Contraste con CTA pasivo "link in bio": cuando ofrecen un **entregable concreto por comentario** — preview, calendario o créditos — el ratio comentario/like se dispara entre `40%` y `92%`.)*

---

## 2. Mecánicas visuales y narrativas reutilizables (5 Reels clave)

| Mecánica | Reel / timestamp | Cómo funciona | Adaptación B2B para `agency-video-suite` |
| :--- | :--- | :--- | :--- |
| **Pivote de 4 beats ultra-secos** | `Deq1nUPMqtr` (`0–3 s` → cierre) | Corte seco entre fondo con textura dither (`"A business"`) → blanco con nube de marcas (`"An idea"`) → acento (`"Now"`) → **negro puro** (`"Meet"`). | Excelente apertura faceless de `4–6 s` para presentar rediseño o servicio sin rodeos. |
| **Saturación de dolor → negro → alivio** | `Degd5KSCgf4` (`0–3 s` → cierre) | Abre con oficina oscura saturada de notificaciones → macro de ojo cansado → corte a **negro puro** con 1 frase (`"None of this is your job anymore"`) → estudio soleado tranquilo + tarjetas de métricas (`+45%`, `+102%`). | Estructura lista para vender landings/automatizaciones/CRM (el estrés manual de WhatsApp/Excel vs. calma operativa). |
| **Fricción legacy → clic en `X` → UI limpia** | `DfjdYOcMB8d` (`0–3 s` → demo) | Muestra ventanas de error estilo Windows XP / banner feo → cursor pulsa la `X` y limpia la pantalla → corta directo a la interfaz nueva (`Chat-first` + calendario mensual). | **Gold standard** para `agency-screen-demo` antes/después: mostrar la web rota/lenta y cerrarla literalmente para revelar el resultado. |
| **Lista limpia de segmentos con puntos** | `DfereUMhhHk` (beat 2) | Diapositiva blanca sobria con puntos de color y lista corta (`Brands, Innovators, Partners, Agencies, Creators, Businesses`) + titular `"All around the world"`. | Presentar nichos o entregables en 1 pantalla limpia sin grillas de cajas. |
| **UI real en monitor + historia de construcción** | `DeKJb4Es93r` (beat 2–3) | Studio Display con biblioteca real de anuncios + MacBook con flujos de Figma + texto cinético (`"SIX MONTHS"`, `"and actually useful"`). | Prueba de trabajo real en agencia (`agency-screen-demo`): mostrar Figma + web desplegada en plano real. |
| **Series numeradas (`EP. 01–05`)** | Grid de Reels dic 2026 | Mismo encuadre y etiqueta `EP. XX` en todas las entregas del mismo formato (`Holo Makeover`). | Replicar para auditorías semanales de clínicas/alojamientos (`Auditoría #01`, `#02`, etc.). |

---

## 3. Filtro Anti-Slop (`IMPECCABLE-VIDEO-FLOOR.md`)

### Qué **SÍ** adoptar
- **Guiones de dolor → corte seco a negro → prueba limpia**, en vez de intros con logo.
- **UI real y pantallas reales** + contraste claro/oscuro por intención dramática.
- **Mascota o ancla visual consistente** (en agencia: tu retícula `.k-crop` / sistema visual fijo o un recurso propio recurrente) + **numeración de serie** (`EP. XX`).
- **CTA interactivo de valor** en comentarios (ej. *"comenta `WEB` o etiqueta tu negocio y reviso el primer pantallazo"*), alineado a **un solo CTA** honesto.

### Qué **NO** adoptar (conflictos con Anti-Slop / tono B2B)
- **Gradientes violetas/rosas/aura radial y glows** (`Deq1nUPMqtr`, `DfereUMhhHk`, `Dei91FKsmB1` con script violeta): prohibidos por la regla global anti-slop. En `agency-kit` usamos color plano + contraste alto (`var(--k-ground)`, `var(--k-chalk)`, `var(--k-signal)`).
- **Exceso de glassmorphism** (`Degd5KSCgf4` apertura): solo justificable brevemente como metáfora de caos/notificaciones o sobre foto óptica real, nunca como estilo por defecto.
- **Stunts/memes extremos** (billetes en abanico `Df16xQsslPh`, mortal hacia atrás `DeKJb4Es93r`, noticias TV 80s `Df4ye0ys_4K`): restan sobriedad para vender webs/SaaS B2B a dueños de negocio.
- **Mezcla de script cursivo + sans en portadas** (`EP. 01–05`): mantener las **2 fuentes fijas** del canal.

---

## 4. Para completar los *contact sheets / spritesheets* reales de los videos
Cuando los MP4 estén en `references/03_commercial-story-scripts/tryholo/raw/` (descargados manualmente o vía `yt-dlp --cookies cookies.txt`), correr:

```powershell
python .\tools\make-ref-sheets.py .\references\_raw\tryholo --out .\references\tryholo\sheets
```

Esto genera `<video>_full-sheet.jpg` (`48` frames con timestamp), `<video>_intro-1fps.jpg` (`1 fps`, primeros `20 s`) y `analysis.csv` (cortes `scene > 0.18`, cortes/min, LUFS, true peak, silencios).
