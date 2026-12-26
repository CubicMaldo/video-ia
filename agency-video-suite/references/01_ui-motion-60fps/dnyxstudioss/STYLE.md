# Análisis de referencia: @dnyxstudioss — `concept ad for sidechime` (`DhKX1tpx2rP`)

> **Método (2026-12-22):** inspección en navegador + descarga pública vía `yt-dlp` sin cookies (`references/01_ui-motion-60fps/dnyxstudioss/raw/DhKX1tpx2rP.mp4`, `1.5 MB`) + *spritesheets* reales con `tools/make-ref-sheets.py` (`sheets/DhKX1tpx2rP_full-sheet.jpg` `36` frames, `DhKX1tpx2rP_intro-1fps.jpg` `1 fps`, `analysis.csv`).
> - **Hoja de cálculo incluida:** [beats.csv](beats.csv) (`7` beats completos).
> - **Medición técnica real (`analysis.csv`):** **`18.09 s`** · `1620×1080` (`3:2`) @ **`24.0 fps`** · `5` cortes (`scene > 0.18`, `16.6/min`) · **`-14.0 LUFS`**, true peak `-2.2 dBFS`, LRA `2.8 LU`, `0` silencios ≥ 1 s.
> - **Límite:** audio medido, no escuchado de oído.

---

## 1. Ficha del post y métricas (`2026-12-22`)

| Campo | Dato observado |
| :--- | :--- |
| URL | `https://www.instagram.com/p/DhKX1tpx2rP/` (`dnyxstudioss/reel/DhKX1tpx2rP/`) |
| Tipo / duración | Video/Reel (encuadre `16:9` widescreen dentro del player de IG, loop `~17–18 s`) |
| Autor | `dnyx` (`@dnyxstudioss`, verificado · `9,065` seguidores · `95` publicaciones · `53` seguidos) |
| Especialidad del estudio | Concept ads y launch videos SaaS/tech (`Perch`, `Tooly`, `Lovable`, `Sidechime`) · `www.dnyxstudios.com` |
| Fecha de publicación | `2026-12-20` (`2026-12-20T07:31:49.000Z`) |
| Caption literal | `concept ad for sidechime` |
| Audio | `Brent Faiyaz • Best Time` |
| Vistas | `21,300` (`21,3 mil` en 2 días) |
| Engagement | `1,367` likes (**`6.42%`** likes/vistas) · `232` shares (**`1.09%`**) · `32` reposts · `25` comentarios |

**Lectura:** a diferencia de `@tryholo.ai` (que optimiza comentarios con *lead magnets*), este anuncio prioriza **craft puro y guardados/shares** (`6.42%` likes/vistas es altísimo en solo 48 h). Es el referente más cercano a un video comercial **faceless de SaaS/agencia** en HyperFrames.

*(Detalle de contexto visto en comentarios: `intro looks familiar` — la apertura negra `->` con cursor parpadeante es un trope muy reconocido en launch videos SaaS; conviene tomar el ritmo pero diferenciar el motivo visual de marca.)*

---

## 2. Desglose beat por beat (`~17–18 s`, loop continuo)

| # | Tramo aprox. | Tipo | Texto en pantalla (literal) | Visual / fondo | Movimiento y transición |
| :- | :--- | :--- | :--- | :--- | :--- |
| 1 | `0:00–0:02` | `hook` | `-> Somewhere [globe] just now\|` + whispers periféricos (`Asked 4 minutes ago on Threads`, `Matched a recommendation request`, `"Any recommendations?" spotted on X`, `Reply approved`) | Negro mate (`#000`/`#0D0D0D`), flecha `->` azul (`#1E88FF`), caret blanco, globo pixel azul inline | Typewriter secuencial + fade tenue en esquinas; corte/zoom al lienzo claro |
| 2 | `0:02–0:04.5` | `discovery` | `Asked on Threads`, `Reply approved_`, `Spotted on X`, `Drafting reply` | Retícula clara menta/crema (`#EEF4F2` → `#F2F0E6`) con tiles pastel que parpadean + globo pixel/dither azul + fotos reales cuadradas + marcadores cuadrados naranja (`#F59E0B`) | Rotación continua del globo + pop-in orbital de fotos y tags |
| 3 | `0:04.5–0:07.5` | `prompt_demo` | `someone needed your product_` · `AGENT 1 ⌄` | Crema micro-grid (`#F3F1E8`) + card blanca redondeada con sombra suave, clip, pill `AGENT 1 ⌄`, icono y botón `↑` | Punch-in dinámico a la derecha → cursor macOS (`↖`) pulsa `↑` → barrido hacia arriba |
| 4 | `0:07.5–0:11.5` | `core_demo` | Card 1: `mayabuilds` `2m` *"Does anyone know a good tool for tracking brand mentions?"* · Card 2: `sidechime` `1m` `[✦ Generated reply]` *"@mayabuilds we built Sidechime for exactly this..."* | Crema micro-grid (`#F3F1E8`); 2 cards blancas tipo Threads; placeholder azul claro (`#B8D7F5`) antes de materializar Card 2 | Placeholder → snap a UI nítida → cursor (`↖`) cruza al avatar de `sidechime` → feed colapsa hacia arriba |
| 5 | `0:11.5–0:14.5` | `proof_counter` | `6,533` → `8,012` → `8,900` | Crema micro-grid (`#F3F1E8`) + ladrillos/cards blancas tenues escalonadas atrás + pill central con icono de chat | Odómetro tabular rápido (`tabular-nums`) + revelación de red de cards atrás |
| 6 | `0:14.5–0:17` | `brand_reveal` | `sidechime` (letras `@`, `m`, `e` sueltas antes de encajar) | Crema micro-grid (`#F3F1E8`), wordmark geométrico negro centrado | Ensamblado cinético por letra → lockup estático → corte seco a negro |
| 7 | `0:17–0:18` | `endcard_loop` | `dnyxstudios` | Negro mate (`#000`/`#0D0D0D`), wordmark blanco centrado | Firma de `1 s` que reinicia limpio hacia `-> \|` del frame 0 |

---

## 3. Mapeo directo a `agency-kit` (`HyperFrames`)

- **Lienzo claro de ingeniería:** el micro-grid crema `#F3F1E8` / menta `#EEF4F2` valida directamente el `.k-stage--light` de `kit.css` (con retícula de puntos/cuadrícula sutil en vez de fondos planos vacíos).
- **Marcadores cuadrados pequeños de acento** (`#F59E0B` en Sidechime → `var(--k-signal)` en nuestro kit) guían la mirada sobre fotos y estados sin necesidad de cajas gigantes.
- **Demo en 1 flujo continuo (`Prompt → Clic ↑ → Respuesta generada → Odómetro → Marca`):** sirve como esqueleto de **18 s** para vender CRM, agentes de voz/WhatsApp o automatizaciones de agencia.
- **Odómetro tabular (`tabular-nums`)** cumple directo `IMPECCABLE-VIDEO-FLOOR.md`. **Regla obligatoria:** toda cifra mostrada en nuestros videos debe ser real y estar en `episodes/<ep>/facts.md` (`script-proof`).
- **Loop `17–18 s`:** terminar sobre el mismo negro mate del arranque hace que el video se repita sin salto brusco (ideal para Reels/Shorts).
- **Otros visuales vistos en el perfil (`final_step_385.png`):** MacBook limpio en estudio claro con ventanas UI flotando y plano cenital oscuro de laptop rodeado de post-its (`"Write it down"`).

---

## 4. Filtro Anti-Slop (`IMPECCABLE-VIDEO-FLOOR.md`)

### Qué **SÍ** adoptar
- **Ritmo compacto (`~2.5 s` por beat, `7` beats en `18 s`)** sin voz ni relleno.
- **UI realista con causa visible:** cursor entra → pulsa botón → el estado cambia → placeholder se convierte en respuesta real.
- **Contraste negro mate ↔ micro-grid claro**, una sola idea por cuadro y cifras tabulares.
- **Fotos reales cuadradas** flotando junto a etiquetas cortas (priorizar foto real sobre iconos planos).

### Qué **NO** adoptar / adaptar
- **Morado/bígaro en el icono y botón `↑`** (`#6C72E8` / `#7379E6`): sustituir por el acento fijo del canal (`var(--k-signal)` o el que se apruebe).
- **Glow azul en flecha `->` y placeholder `#B8D7F5`:** en `agency-kit` usar trazo/borde limpio y tinte plano sin halo offset 0.
- **Apertura `-> Somewhere [globe] just now|` literal:** ya resulta familiar en SaaS (`intro looks familiar` en los propios comentarios). Mantener la mecánica typewriter/susurro periférico, pero con un motivo visual propio del cliente (p. ej. consulta de WhatsApp / clínica / hotel real).

---

## 5. Para generar el *contact sheet / spritesheet* completo
Con el MP4 en `references/01_ui-motion-60fps/dnyxstudioss/raw/`, ejecutar:

```powershell
python .\tools\make-ref-sheets.py .\references\_raw\dnyxstudioss --out .\references\dnyxstudioss\sheets --tiles 36 --intro-sec 18
```
