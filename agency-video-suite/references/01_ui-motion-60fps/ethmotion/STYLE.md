# Análisis de estilo: @eth.motion (Instagram)

> **Método (2026-12-22):** inspección en navegador + descarga pública vía `yt-dlp` sin cookies (**`7/7` Reels**, `9.0 MB` en `references/01_ui-motion-60fps/ethmotion/raw/`) + **`14` *spritesheets* reales** con `tools/make-ref-sheets.py` (`sheets/*_full-sheet.jpg`, `*_intro-1fps.jpg`, `analysis.csv`).
> - **Hojas de cálculo incluidas:** [reels.csv](reels.csv) (`7` filas) · [beats.csv](beats.csv) (`24` beats).
> - **Mediciones reales (`analysis.csv`):** **`60 fps`** (`1916×1078`) en sus 3 piezas estrella: `Clyro` **`17.37 s`** (`0` cuts, `-14.1 LUFS`) · `ethkit` **`16.60 s`** (`0` cuts, `-14.2 LUFS`) · `Granola` **`18.97 s`** (`4` cuts / `12.7/min`, `-14.1 LUFS`); cuadradas `1:1` (`Airbnb` **`18.80 s`**, `Shop` **`8.13 s`**, `Memories` **`15.87 s`** / `7` cuts) y `Pinterest` **`12.50 s`**.
> - **Hallazgo extra detectado en *spritesheet* (`ethkit`):** arranca desde la pill *Dynamic Island* (`0:00.000`) y además de la grilla `4×4` añade un anillo radial **`And so much more.`** (`0:12.4–0:13.8`).
> - **Límite:** audio medido, no escuchado de oído.

---

## 1. El perfil en cifras (`2026-12-22`)

| Campo | Dato observado |
| :--- | :--- |
| Handle / estado | `@eth.motion` (no verificado) |
| Seguidores / siguiendo | **`303` seguidores** · `39` seguidos |
| Publicaciones | `7` (todas Reels) |
| Bio literal | `Motion designer & editor · UK` / `Free AE toolkit + hire me ⬇️` |
| Enlaces | `ethkit.co` (toolkit AE gratis) · `ethmotion.studio` (portfolio) · Discord |
| Highlights | `💻`, `me` |
| Stack declarado | Adobe After Effects + extensión propia `ethkit` (curvas Bezier, presets texto, `.srt`, bounce sin expresiones) |

### 1.1 Inventario completo (`7` Reels — ver [reels.csv](reels.csv))

| # | Reel / concepto | Vistas | Múltiplo vs. subs (`303`) | Likes | Shares | Fecha |
| :- | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | [Clyro motion study](https://www.instagram.com/eth.motion/reel/DhJQaaKAOeo/) *(pinned, crédito `@creatoroly`)* | **`54,000`** | **`178.2×`** | `1,705` (`3.16%`) | `554` (`1.03%`) | `2026-12-19` |
| 2 | [ethkit launch](https://www.instagram.com/eth.motion/reel/Dg0l-1JgLJ-/) *(producto propio)* | `3,824` | `12.6×` | `153` (`4.00%`) | `44` (`1.15%`) | `2026-12-11` |
| 3 | [Airbnb concept ad](https://www.instagram.com/eth.motion/reel/Db0CvCoglkn/) | `3,223` | `10.6×` | `51` (`1.58%`) | `9` (`0.28%`) | `2026-08-09` |
| 4 | [Granola AI concept launch](https://www.instagram.com/eth.motion/reel/Dg5sSJKACSE/) | `902` | `3.0×` | `20` (`2.22%`) | `6` | `2026-12-13` |
| 5 | [Shop app UI concept](https://www.instagram.com/eth.motion/reel/DbJNmCOgD0j/) | `493` | `1.6×` | `8` (`1.62%`) | `2` | `2026-07-23` |
| 6 | [Pinterest UI concept](https://www.instagram.com/eth.motion/reel/DbsdDkfgp_V/) | `441` | `1.5×` | — | — | — |
| 7 | [Memories app concept](https://www.instagram.com/eth.motion/reel/DcOKLEXt6DY/) | `433` | `1.4×` | — | — | — |

**Lectura clave:** una cuenta de solo `303` seguidores logró `54 K` (`178×` sus seguidores) y `554` *shares* replicando una estética **Apple-grade light UI** en **`12–20 s`**. Su portada de producto (`ethkit`: panel 3D inclinado + botón `Bounce` ampliado + cursor + titular de 2 palabras + badge negro `FREE`) logró **`4.00%` likes/vistas** y **`1.15%` shares/vistas** — el mejor ratio del canal.

---

## 2. Mecánicas de *UI Motion* reutilizables (5 Reels — ver [beats.csv](beats.csv))

| Mecánica | Reel / tramo | Qué hace | Aplicación en `agency-video-suite` (`HyperFrames`) |
| :--- | :--- | :--- | :--- |
| **Pill swap en titular** | `DhJQaaKAOeo` `0:00–0:03` | `"the store that"` + pill (`builds` → `sells` → `automates`). | Gancho limpio de `2–3 s` para webs/SaaS (sin glow en la pill). |
| **Recorte físico en medio de frase** | `DhJQaaKAOeo` `0:05–0:07` | `"hire a"` + `[factura de papel arrugada]` + `"developer"`. | Contraste táctil brillante para auditorías (mostrar factura/WhatsApp/papel real frente a UI limpia). |
| **Prompt → barra de progreso real** | `DhJQaaKAOeo` `0:10–0:13` | `"bring my stuff from shopify"` → `"Transfering... 69%"` (nota: cuidar ortografía `Transferring`). | Demo instantánea de migración/onboarding/automatización en `agency-screen-demo`. |
| **Pivote blanco → dark UI → blanco** | `Dg0l-1JgLJ-` `0:09–0:13` | Pasa de lienzo claro a UI oscura (`#0F1115` para módulo `Captions .srt` + timeline pills + playhead) y regresa a grilla `4×4` limpia en blanco. | Misma disciplina light/dark que `pxLhQm0jlPE` (`@tempolabb`) pero mucho más sobria. |
| **Cierre *Dynamic Island* / colapso a pill** | `Dg0l-1JgLJ-` `0:16–0:19` | Endcard blanco con CTA negro `ethkit.co` que se encoge a pill oscura tipo Dynamic Island antes de reiniciar el loop. | Cierre elegante y compacto para demos SaaS `15–20 s`. |
| **Búsqueda gigante → cursor → mapa/card** | `Db0CvCoglkn` `0:03–0:09` | Barra de búsqueda macro con sombra suave → cursor pulsa lupa → card de hotel sobre mapa desenfocado + `"book?"`. | Ideal para demos de **alojamientos del Caribe** (`Lead_Engine_Caribe_HUB`) y reservas directas. |
| **Transcripción viva → checklist → pregunta IA** | `Dg5sSJKACSE` `0:03–0:14` | Nota en vivo → `"Generate notes"` → `"Next steps"` → `"Write follow up email"` → prompt IA con respuesta de `"From 6 meetings this week"`. | Esqueleto exacto para vender automatizaciones de CRM / seguimiento / agente de voz IA. |
| **Stepper 4 pasos → checkout → morph ✓** | `DbJNmCOgD0j` `0:03–0:15` | Feed → barra de 4 pasos + ruta en mapa → resumen precios → clic en `"Checkout"` → botón se transforma en `"Order Confirmed! >"`. | Excelente secuencia de conversión para tiendas e-commerce o reservas web. |

*(Referencia adicional anotada en el caption de `DhJQaaKAOeo`: **`@creatoroly`** — autor original del edit de Clyro que `@eth.motion` recreó cuadro por cuadro.)*

---

## 3. Filtro Anti-Slop (`IMPECCABLE-VIDEO-FLOOR.md`)

### Qué **SÍ** adoptar
- **Portada ultra-limpia:** `ethkit` (1 panel inclinado + 1 control ampliado con cursor + 2 palabras) o marca centrada sobre blanco puro (`54 K`).
- **Canvas claro limpio** (`#FFFFFF` / `#FAF9F6`) + tinta grafito (`#111111`–`#1D1D1F`) + **1 solo acento** por video + contraste puntual oscuro (`#0F1115`).
- **Duración `12–20 s`**, causa visual clara (cursor → clic → cambio de estado) y cierre que reinicia el loop sin aire muerto.
- **Un detalle táctil real** (foto de habitación, factura en papel) rompiendo el vector plano.

### Qué **NO** adoptar / adaptar
- **Glow en pill azul** (`DhJQaaKAOeo` `0:00–0:03`): usar color plano limpio (`var(--k-signal)`).
- **Fuente tipo `SF Pro` / `Inter` por defecto:** respetar la regla global Anti-Slop de usar una display con carácter (p. ej. `Bricolage Grotesque` de `test-01`).
- **Acento morado de marca externa** (`#5A31F4` en Shop `DbJNmCOgD0j`): sustituir por el acento fijo del canal.
- **Erratas sutiles en UI:** `"Transfering..."` (falta `r`) en `DhJQaaKAOeo` y `"Apple airpod Pro 2"` en `DbJNmCOgD0j`.

---

## 4. Para generar los *contact sheets / spritesheets* reales
Coloca los MP4 en `references/01_ui-motion-60fps/ethmotion/raw/` y ejecuta:

```powershell
python .\tools\make-ref-sheets.py .\references\_raw\ethmotion --out .\references\ethmotion\sheets --tiles 36 --intro-sec 16
```
