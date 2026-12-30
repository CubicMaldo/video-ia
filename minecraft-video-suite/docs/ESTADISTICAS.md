# Estadísticas del canal (`@cubictron` / `@cubic.tron`)

Registro histórico de métricas reales multiplataforma y hallazgos accionables. Los datos crudos por episodio viven en [episodes/retention-tracker.csv](../episodes/retention-tracker.csv) y los hooks medidos en [references/hooks-swipe.md](../references/hooks-swipe.md).

---

## 29-12-26 (15:27 GMT-5) — Diagnóstico `ep05-pechera` (~26 h YT/IG, ~21 h TT) vs. `ep04-sift`

### Resumen en vivo

| Episodio | Duración | YouTube Shorts (`@cubictron`) | TikTok (`@cubic.tron`) | Instagram Reels (`@cubic.tron`) |
| :--- | :---: | :--- | :--- | :--- |
| **`ep05-pechera`** | 120 s | **`4,620`** (`4.7K` Studio · `2.9K` int. · `2.0K` únicos) · `66.5 h` · `+7` subs · `68` L · `4` com · `0` comp · **`82.1%`** apertura · **`64.3%`** @0:30 · **`1:05` / `54%`** AVD *(tarjeta: `1:10`)* · TV **`34.3%`** (`1:06` AVD) · Cel **`56.2%`** (`1:05`) | **`64K`** (23 h) · **`1,354 h 52 m`** · **`50.88 s` AVD** *(+10.3% vs `ep04`)* · **`25.2%` comp.** · **`58%` @0:08** *(+3 pp)* · **`+181` seg.** *(+66%)* · **`8,494` L** · **`1,004` guard.** · **`222` comp.** · `30` com · `99.1%` Para ti | **`29,744`** (~26 h · **`20,014` esp.**, **`1.49×`** vistas/esp.) · **`2,903` int.** (`97.6/1K`) · **`2,410` L** · **`308` guard. (`10.36/1K`, +80%)** · **`131` comp. (`4.40/1K`, +28%)** · `46` reposts · `7` com · `99.8%` no seg. *(perfil: `147` seg.)* |
| **`ep04-sift`** *(hoy)* | 105 s | **`19,555`** (`19.6K` Studio · `11.1K` int. · `10.8K` únicos) · `275.7 h` · `+24` subs · `308` L · `7` com · `1` comp · **`87.3%`** apertura · **`78.3%`** @0:30 · **`1:17` / `74%`** AVD · TV **`31.3%`** (**`1:27`** AVD) · Cel **`57.6%`** (`1:14`) | **`79.3K`** · **`12.4K` L** · `934` guard. · `241` comp. · `48` com *(Studio 28-dic: `46.11 s` AVD, `28.1%` comp., `1,358 h 20 m`, `+109` seg.)* | **`51,937`** (4 d · **`32,307` esp.**, **`1.61×`** vistas/esp.) · **`4,937` int.** (`95.1/1K`) · **`4,361` L** · **`299` guard. (`5.76/1K`)** · **`179` comp. (`3.45/1K`)** · `88` reposts · `10` com · `99.9%` no seg. |

- **Comparación justa (~20.5–26 h):**
  - **YouTube:** `ep05` **`4,620`** (~26 h) vs. `ep04` `6,182` (~20.5 h) → `11,404` (~29 h): **~−50 %** al mismo punto.
  - **TikTok:** `ep05` **`62.6K`** (~21 h, ya superó guardados totales de `ep04`: `1,004` vs `934`) vs. `ep04` `~30K` (~20.5 h): **>2× más rápido**.
  - **Instagram:** `ep05` arrancó 2× arriba (`12.8K` vs `6.3K` a ~5.7 h), pero a ~26 h marca **`29.5K`** vs. `32.9K` (`~20.5 h`) / `49K` (`~29 h`) de `ep04`.
- **Nota de metadatos reales (`ep05` YT `IHc1zH6v0UU`):** durante las primeras 24 h el título fue **`La segunda regla del Sift: ni el netherite te salva`** *(buen título, sin `#minecraft`; el CTA `Comenta FRIJOL y sígueme para más videos.` se añadió después, el 29-dic, por lo que NO causó la caída del primer día)*. **Tags Studio: `0/500`** *(vs. 13 tags / `202/500` en `ep04`)*. Video relacionado: `ep04 → ep05` sí estaba puesto; `ep05 → ep04` estaba en `Ninguno`.

### Causa raíz verificada (por qué cayó YouTube mientras TikTok voló)

1. **Causa #1 — Retención en YouTube/TV (Feed de Shorts = `96.7%`):**
   - `Viewed vs. Swiped`: `87.3%` → **`82.1%` (−5.2 pp, +41 % descarte inicial)**.
   - Retención @ `0:30`: `78.3%` → **`64.3%` (−14.0 pp)**; AVD: `74%` (`1:17`) → **`54%` (`1:05`, −20.0 pp)**; final: `~55%` → **`~35%` (−20 pp)**.
   - **TV (`34.3%` de las vistas / `37.6%` del watch time):** cayó de **`1:27` → `1:06` (−21 s)**; en `ep04` la TV empujaba el video (+13 s vs. celular) y en `ep05` se igualó al celular (`1:05`).
2. **Medición técnica sobre los MP4 exportados:**
   - **Oscuridad y color:** brillo medio `87.2` → **`57.6` (−34 %)** · saturación `77.4` → **`57.7` (−25 %)** · cuadros oscuros (`luma < 70`) `48.6%` → **`81.7%` (+33.1 pp)** · tramo oscuro continuo más largo `21 s` → **`67 s` (3.2×)** (`0:30–1:30` en la cueva oscura, `luma 34–46`).
   - **Ritmo y duración:** `105 s` → **`120 s` (+14 %)** · planos `16` (`6.5 s` prom.) → **`12` (`10.0 s` prom., +53 %; planos `5–8` = `51.8 s`, plano `8` = `19.1 s`)** · cortes fuertes (`diff > 35`) `13.1/min` → **`9.0/min` (−31 %, `33 s` sin corte `0:34–1:07`)** · frases de voz `40.8/min` (`71`) → **`29.6/min` (`59`, −27 %)**.
   - **`0:00–0:09` sucio y lento:** en `0:00–0:03` los subtítulos (*«Ni con netherita» / «sobrevives»*) chocaban con la barra de corazones y el rótulo inferior decía **`NO TE SALVA`** (sin nombrar *netherite*); en `0:04–0:09` pasó **5 s** en la habitación marrón oscura mostrando la espalda de Steve (`luma 30–41`), frente a los cortes rápidos de la Ancient City en `ep04`.
3. **Causa secundaria — Tags vacíos (`0/500`) y sin `#minecraft` en título:**
   - Search en YT (`2.3%`) se contaminó con **`anime` (`5.5%`), `dibujos animados` (`5.5%`), `anika` (`2.7%`), `blasphemous` (`2.7%`)**. Pudo ensuciar levemente la audiencia semilla inicial, pero no explica la caída de **−21 s** en TV.

- **Instagram Insights (`29-dic 16:05`):** `ep05` superó ya los guardados totales de `ep04` (**`308`** vs `299`, **`+80 %`/1K**) y compartidos/1K (**`4.40`** vs `3.45`, **`+28 %`**), con `97.6` int./1K vs `95.1`. La única métrica que bajó fue **vistas/espectador (`1.61× → 1.49×`, −7.5 %)** por mayor duración (`120 s`) y `67 s` oscuros. Aún **no hay Trial Reels** (`147` de `500` seguidores requeridos): la prioridad en IG es subir conversión a seguidor ligando el CTA al *cliffhanger*.
- **TikTok Studio (`29-dic 16:07`, `ep05-pechera`):** dos olas virales (`~8.8K/h` h6, valle `~1.4K/h` h12–13, `~6.3K/h` h18, todavía `~3.2K/h` h23); `11%` dio like en `0:00`; tráfico `99.1%` *Para ti*, `0.4%` perfil, `0.1%` buscar; audiencia **`70%` H / `29%` M**, **`86%` de 18–34** (`44%` 18–24, `42%` 25–34), **México `48.7%`**, Perú `8.7%`, Colombia `8.3%`, Argentina `5.7%`, Chile `5.0%`. Top palabras en comentarios: `solo queda`, `nueva actualizacion`, `menos mal` (1 c/u; `FRIJOL` no apareció en el top).

### Aprendizajes / umbrales para `ep06+`

- **Brillo/color (TV + móvil):** luma media **`≥ 80`**, saturación **`≥ 70`**, **máx. `20 s` oscuros continuos (`luma < 70`)**. Verificado con aviso automático en `qa-export.ps1` (`minAvgLuma: 70`, `maxDarkRunSec: 20` en `suite.json`).
- **Duración y ritmo:** volver a **`85–105 s`**, planos **`≤ 6–7 s`**, **`≥ 12` cortes fuertes/min**, frases cortas **`≥ 38–40/min`**.
- **Apertura `0:00–0:09`:** cero colisión entre subtítulo, barra de corazones y rótulo (el rótulo debe entenderse solo); sin 5 s oscuros de espaldas tras el gancho.
- **Checklist YT antes de publicar:** título limpio **sin CTA** + `#minecraft` / tema, tags `300–450/500`, crédito Blender + mod en descripción y **video relacionado bidireccional**.
- **Mantener lo ganador de TikTok (`62.6K` / `1,004` guardados):** 1ª persona seca, mecánica real útil, Frijol/Singer/«redondo», consultas activas (`the sift como entrar`, `blub minecraft`, Warden/Singer).

---

## 28-12-26 (18:53 GMT-5)

### Resumen multiplataforma (5 episodios publicados)

| Episodio | Publicado | Duración | YouTube Shorts (`@cubictron`) | TikTok Studio (`@cubic.tron`) | Instagram Reels (`@cubic.tron`) | Total comb. |
| :--- | :---: | :---: | :--- | :--- | :--- | :---: |
| **`ep04-sift`** *(HIT ×3)* | 25-12-26 | 105 s | **19,503** (`11.1K` int.) · **305 likes** (1.6%) · `87.3%` apertura · `1:18` / `74%` · `78.3%` @0:30 · `+24` subs · 7 com · 1 comp · **`3.87×`** | **72.4K** (`72K` Studio) · **10.9K likes** (15.1%) · 815 guard · 207 comp · 43 com · **1,358 h 20 m** · `46.11 s` AVD · `28.1%` comp · `+109` seg · **`68.37×`** | **51.4K** · **4,318 likes** (8.4%) · 10 com · *(`87`/`172`)* · **`25.01×`** | **143,303** |
| **`ep05-pechera`** *(~5.8 h)* | 28-12-26 | 120 s | **1,707** *(1.9K res. / `1.1K` int.)* · **34 likes** (2.0%) · `76.0%` apertura · `0:57` / `48%` · `+3` subs · 3 com | **63** *(pub 17:49, ~1 h)* · **11 likes** (17.5%) · `24.36 s` AVD · `7.3%` comp · *(+ post privado `13:24`: 84 v / 19 L)* | **12,800** *(~5.7 h)* · **1,046 likes** (8.2%) · 2 com (`FRIJOL`) · *(`22`/`19`)* · **`6.23×`** | **14,570** |
| **`ep02-golem-3-bloques`** | 22-12-26 | 31 s | 8,166 (`3.9K` int.) · 61 likes · `69.4%` · `0:24` / `79%` · `+13` subs · 3 comp · `1.62×` | 1,560 · 69 likes · 5 com · 9 guard · 1 comp · `19.2 s` AVD · `51.7%` comp · `+3` seg | 2,055 · 51 likes · 2 com | 11,781 |
| **`test-1.0-mc`** | 21-12-26 | 41 s | 5,040 (`2.7K` int.) · 45 likes · `67.9%` · `0:27` / `67%` · `+7` subs · 2 comp · `1.00×` | 558 · 33 likes · 3 com · 8 comp · 1 guard · `14.99 s` AVD · `26.7%` comp · `+1` seg | 1,991 · 58 likes · 1 com | 7,589 |
| **`ep03-memoria-puerta`** | 22-12-26 | 12 s | 2,009 (`828` int.) · 16 likes · `46.1%` · `0:12` / `100%` · `+1` sub · `0.40×` | 458 · 30 likes · 2 com · 1 comp · 1 guard · `6.48 s` AVD · `22.6%` comp · `+2` seg | 258 · 10 likes | 2,725 |

- **Medianas (28-12-26):** YouTube **`5,040`** *(5 eps)* · Instagram **`2,055`** *(5 eps)* · TikTok **`1,059`** *(4 eps ≥ 24 h; `558` incluyendo `ep05` de ~1 h)*.
- **Nota IG:** los dos contadores adicionales mostrados por Instagram web (`87`/`172` en `ep04`, `22`/`19` en `ep05`) corresponden a los botones bajo likes y comentarios, pero no se etiquetan como guardados/compartidos/reposts sin confirmar orden visual.
- **Seguidores / suscriptores (vs. 26-12-26):**
  - YouTube **`3,865`** (**`+38`** en 28 d; `39.2K` vistas 28 d, `446.8 h`, `5,495` vistas en 48 h, `95%` usuarios nuevos / `4%` ocasionales / `0%` habituales).
  - TikTok **`101`** (**`+37`** desde 64 el 26-dic; `11.1K` likes acum.; 7 d: `79.5K` vistas, `329` perfil, `7.5K` likes, `42` com, `137` comp, `99.6%` Para ti).
  - Instagram **`88`** (**`+37`** desde 51 el 26-dic).

### Comparación de arranque: `ep05-pechera` vs. `ep04-sift`

| Plataforma | `ep04-sift` (25-12 · ~3.4 h) | `ep05-pechera` (28-12 · ~5.7 h YT/IG, ~1 h TT) | Lectura |
| :--- | :--- | :--- | :--- |
| **YouTube** | 1,380 · `74.8%` · `0:49` (`47%`) · 40 L | **1,707** (`1.9K` res.) · **`76.0%`** · **`0:57` (`48%`)** · 34 L · `+3` subs | **Ligeramente arriba** en apertura y retención % (`+1.2 pp` y `+1 pp`). |
| **Instagram** | 6,267 · 444 L | **12,800 · 1,046 L (`8.2%`)** · 2 com (`FRIJOL`) | **~2× más rápido** que `ep04-sift` al arranque. Ya supera `6×` la mediana del canal. |
| **TikTok** | 75 *(post original portada oscura)* → resubido `49K` → `72.4K` | **63** (`17:49`) · 11 L (`17.5%`) · `24.36 s` AVD · `7.3%` comp *(+ post privado `13:24`: 84 v / 19 L)* | Muestra muy temprana (~1 h). Vigilar si la resubida tras el post privado `13:24` y la duración (`1:59`) frenan el alcance o si despega en 12–24 h. |

### Búsquedas, señales de comentarios y hallazgos

- **Tráfico de búsqueda en TikTok (7 d):** `todo sobre the sift` (`10.9%`), `the sift minecraft` (`8.7%`), `the sift edit` (`6.5%`), `blub minecraft` (`4.3%`), `minecraft THE SIFT 2027` (`4.3%`). En `ep04-sift`: `todo sobre the sift` (`11.6%`), `the sift minecraft` (`9.3%`), `the sift edit` (`7.0%`), `minecraft the sift` (`4.7%`), `the sift como entrar` (`4.7%`).
- **`ep04-sift` sigue vivo a los 3 días:** pasó de `109,404` → **`143,303`** vistas (`+31%` en ~51 h), con YT subiendo **`+71%`** (`11,404 → 19,503`, `3,184` vistas en últimas 48 h) y TT **`+48%`** (`49K → 72.4K`, `100 → 207` compartidos, `519 → 815` guardados).
- **Comentarios nuevos destacados:**
  - Meme `"redondo"` vivo: `dylanantoniosalas` (*"como que redondo"*, 19 h, TT).
  - Lore / teoría del Warden: `el_pataslucas123` (*"y si los warden son los singeers?"*, 1 d, TT), `dee_dee.212` (subió a **34 likes** en TT).
  - Fecha oficial: `deibi.briceo` (subió a **111 likes** en TT: *"la dimensión the sift debe de llegar en enero a Minecraft"*), `soykevin146` (1 d, 4 resp.).
  - Acusación IA: `harold360mas` subió de 8 → **14 likes** (2 d, TT).
  - CTA `"FRIJOL"` en IG (`ep05`): primer comentario orgánico (`sunslixy`, 1 h).
- **Contraste de las 3 hipótesis de `ep05-pechera` (preliminar, ~5.8 h):**
  - *Quién:* gente nueva (el 95% de YT en 28 d sigue siendo nuevo). **Cumpliéndose.**
  - *Frame 0 (`NETHERITE NO`):* `76.0%` en YT (frente a `74.8%` de `ep04` al arranque) e IG `12.8K` en 5.7 h. **Cumpliéndose.**
  - *Retención (`120 s`):* YT marca `48%` (`0:57`, igual que `ep04` al arranque). En TT `24.36 s` / `7.3%` completo en la hora 1: **por validar en 24–48 h** cuando salga la curva de retención de YT y TT supere 100 vistas.
- **Acciones inmediatas:**
  1. Dejar `ep05-pechera` correr 24–48 h antes de tocar nada en TT; enlazarlo como **«video relacionado»** de `ep04-sift` en YT Studio (ahora `ep04` sigue haciendo `3.1K`/48 h).
  2. Responder los comentarios clave de **lore/fecha** (`todo sobre the sift`, Warden/Singer, *"¿cómo entrar?"*) y considerar el **mini-BTS de Blender (15 s)** para capitalizar los `14 likes` del comentario de IA.
  3. Próximo episodio: aprovechar la consulta **`the sift como entrar` (`4.7%`)** + **`blub minecraft` (`4.3%`)** + teoría Warden/Singer.

---

## 26-12-26 (15:35 GMT-5)

### Resumen multiplataforma (4 episodios publicados)

| Episodio | Publicado | Duración | YouTube Shorts (`@cubictron`) | TikTok Studio (`@cubic.tron`) | Instagram Reels (`@cubic.tron`) | Total comb. |
| :--- | :---: | :---: | :--- | :--- | :--- | :---: |
| **`ep04-sift`** *(HIT ×3)* | 25-12-26 | 105 s | **11,404** · **276 likes** (2.4%) · `1.73×` *(Studio 25-dic: 82.7% apertura, 1:04 / 61%, 53.1 h)* | **49,000** · **6,647 likes** (13.6%) · 519 guard · 100 comp · 28 com · **880 h 17 m** · **`47.8×`** | **49,000** · **4,109 likes** (8.4%) · 9 com · **`24.7×`** | **109,404** |
| **`ep02-golem-3-bloques`** | 22-12-26 | 31 s | 8,154 · 60 likes (0.74%) · `1.24×` *(Studio: 69.4% apertura, 0:24 / 79%, 33.1 h, +13 subs)* | 1,520 · 66 likes · 5 com | 2,011 · 47 likes | 11,685 |
| **`test-1.0-mc`** | 21-12-26 | 41 s | 5,032 · 44 likes (0.87%) · `0.76×` *(Studio: 67.8% apertura, 0:27 / 67%, 24.5 h, +7 subs)* | 542 · 31 likes · 3 com | 1,964 · 56 likes | 7,538 |
| **`ep03-memoria-puerta`** | 22-12-26 | 12 s | 1,944 · 15 likes (0.77%) · `0.29×` *(Studio: 45.7% apertura, 0:12 / 102%, 3.5 h, +1 sub)* | 435 · 28 likes · 2 com | 194 · 8 likes | 2,573 |

- **Medianas (4 episodios):** YouTube **`6,593`** · Instagram **`1,988`** · TikTok **`1,025`**.
- **Totales `ep04-sift` (~29 h):** **109,404 vistas** y **11,032 likes** (`6,647 TT + 4,109 IG + 276 YT`).
- **Seguidores / suscriptores:** YouTube **`3,846+`** *(25-dic noche; Studio 26-dic pidió verificación de identidad, así que los totales de YT del 26-dic 15:35 son públicos)* · TikTok **`64`** *(+65 atribuidos al video; el 25-dic 14:10 tenía 4)* · Instagram **`51`** *(el 25-dic 14:10 tenía 11)*.

### Evolución de `ep04-sift` (25-12-26 → 26-12-26)

| Lectura | YouTube (`sOrVVjvSCtc`) | TikTok (`7723329977923423540`) | Instagram (`DhYJ1K4qB3s`) | Combinado |
| :--- | :--- | :--- | :--- | :---: |
| 25-12 · 14:10 (~3.4 h) | 1,380 · 74.8% · 0:49 (47%) · 40 likes | 75 *(post original con portada oscura)* | 6,267 · 444 likes | 7,722 |
| 25-12 · 21:48 (~11 h) | 3,600 · 81.9% · 1:03 (60%) · 71 likes | 12.8K *(resubido)* · ~1,184 likes | 24.3K · 2,074 likes | ~40.7K |
| 25-12 · 22:53 (~12 h) | 4,400 · 82.7% · 1:04 (61%) · 91 likes | 17.8K · ~1,855 likes | 25.8K · 2,206 likes | ~48.0K |
| 26-12 · 07:30 (~20.5 h) | 6,182 · 141 likes *(público)* | ~30K *(reportado)* · 3,472 likes · 305 guard · 20 com | 32.9K | ~69.1K |
| **26-12 · 15:35 (~29 h)** | **11,404 · 276 likes** *(público)* | **49K · 6,647 likes · 519 guard · 100 comp · 28 com** | **49K · 4,109 likes · 9 com** | **109,404** |

### Retención detallada

- **TikTok Studio — `ep04-sift` (`1:44`):**
  - AVD **`44.99 s`**, **`27%`** vio el video completo, **`99.6%` Para ti**, **`880 h 17 m`** totales.
  - **Dos olas virales por hora:** pico ~6.5 K/h en hora 9, valle ~600/h en hora 15–16, segundo pico ~5.8 K/h en hora 23 (todavía en ~3.2 K/h en hora 25).
  - **Curva:** caída rápida de `100%` → ~`55%` en `0:00–0:08` (TikTok marca **`0:01`** como punto crítico), luego **casi plana** hasta `27%` al final.
- **YouTube Studio (curvas calibradas del 25-12-26):**
  - `ep02-golem-3-bloques` (`31 s`): caída fuerte `0:01–0:08` (`160% → 80%`), meseta plana `0:09–0:31` (`73.9% → 58.5%`), bucle limpio sin caída final.
  - `test-1.0-mc` (`41 s`): caída `0:00–0:12` (`139% → 67%`), meseta hasta `0:33` (`48.9%`), **fuga final `0:40 → 0:41`** (`38.7% → 24.2%`, −14.5 pp).
  - `ep03-memoria-puerta` (`12 s`): rechazo inicial (`54.3%` descartó), pero `102%` de retención promedio entre quienes se quedan.
  - `ep04-sift` (`105 s`): curva privada pendiente (Google pidió verificación de identidad el 26-dic; revisable directo en Helium).

### Audiencia real: TikTok vs. YouTube

| Eje | YouTube Shorts (`@cubictron`, 25-12) | TikTok Studio (`ep04-sift`, 26-12) |
| :--- | :--- | :--- |
| **Edad principal** | **25–44 años** (70%–81%; solo 0–2.5% de 13–17) | **18–34 años** (89%: 46% 18–24, 43% 25–34; 6% 35–44) |
| **Género** | ~50/50 (`ep02` 51.5% M / 48.5% H; `test-1.0` 51.6% M / 48.4% H) | **66% H** / 33% M / 1% otro |
| **Países top** | **Colombia** (32%–58%), México (17%–22%), Argentina, Perú, Venezuela | **México (48.0%)**, Colombia (11.2%), Argentina (6.5%), Chile (5.7%), Perú (5.5%) |
| **Dispositivo (horas YT)** | **TV 40%–52%** (visualización en compañía `1.46–1.48`), celular 40%–51% | Móvil |

- *Nota del canal YT (últimos 28 días al 25-12):* 20.1K vistas (15.0K Shorts, 5.0K Videos por *El Taquero Mam0n* de 2019), 88.7% nuevos / 11.3% ocasionales / 0.1% habituales, solo 2% de recurrentes cruza Videos y Shorts.

### Señales de comentarios (oportunidades directas)

- **`"¿el agua no regeneraba?"`** (`tomy8745`, **221 likes** en TT) y **`"Osea te hace daño al tocarla?"`** (`darkmell04`, **43 likes**): verificado en el código real de `mielon-s-the-sift-2.0.6-mc26.3-fabric.jar` (`IchorRegeneration.class` y `ichor_immune.json`):
  - **Sin `Soul Absorption`:** `ichor_soul_drain` cada 10 ticks (0.5 s), atraviesa armadura/encantamientos/escudo (`0.5 / 1.0 / 1.5 / 2.0` según dificultad; lluvia ×0.5); botella = `Instant Damage I`; bola de nieve = `1.0` daño.
  - **`Soul Absorption I` (o mob inmune, incluido `the_sift:blub`):** sin efecto.
  - **`Soul Absorption II` (solo pecheras):** **Regeneración I** (`5 s` botella, `3 s` bola de nieve).
- **Meme interno del canal: `"redondo"`** — apareció en las 3 plataformas (`@MR.zaaa_tornados` YT, `alexandro_139` TT, `ku._ut.ar` y `emiy_flowers` IG) por decir *"azul, redondo"* en Minecraft.
- **Sospecha de IA:** `harold360mas` (8 likes en TT: *"la IA ya mato a los animadores :("*). Necesita mini-BTS de Blender (15 s) y dejar *"animado en Blender"* más visible.
- **Ideas / secuelas:** `@TomásGonzalez-p4i` (YT: *"Regla 2: consigue todos los materiales…"*), `deibi.briceo` (49 likes TT: debate fecha oficial vs. 2027), `dee_dee.212` (7 likes TT: lore del Warden).

### Aprendizajes y reglas para `ep05+`

1. **Primera persona seca por defecto:** unifica voz + cuerpo en pantalla desde el frame 0, baja fricción cognitiva y reduce la sensación de "narrador IA" (`82.7%` apertura vs. `67.8–69.4%` en 3ª persona y `45.7%` sin voz).
2. **Apertura y portada luminosa en 0–1 s:** la resubida de `ep04-sift` en TikTok pasó de `75` → **`49,000`** vistas. La caída en TT (`0:01`) y YT (`0:01–0:08`) ocurre siempre al principio.
3. **Mantener formato serie 90–120 s mientras rinda** (un solo hit, sin probar): con historia, mascota y humor seco sostuvo `61%` AVD en YT y `27%` completo (`44.99 s` AVD) en TikTok.
4. **Racha post-hit (`script-track`):** los siguientes 3–5 episodios siguen la fórmula ganadora (`Segunda regla del Sift` / ichor + `Soul Absorption II` + Frijol + guiño `"redondo"`, o `ep04-dos-bloques` en 1ª persona), más un mini-BTS de 15 s en Blender.
