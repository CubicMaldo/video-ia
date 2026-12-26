# Arquitectura Planificada — Sistema de Plantillas en HyperFrames

> **Estado: BACKLOG / ARCHIVADO TEMPORALMENTE (NO implementado, no bloquea episodios).**
> Hoy el catálogo operativo sigue siendo EffectCraft (`.ectemplate`) en [assets/hud-templates/](../assets/hud-templates/README.md) y los rótulos de `montaje.py`. Retomar solo cuando haya demanda real de ≥ 3 plantillas repetidas en producción.

---

## 1. División de motores (decisión acordada el 2026-12-20)

| Motor | Rol | Cuándo usarlo |
| :--- | :--- | :--- |
| **HyperFrames** *(HTML + CSS + GSAP — **principal, planificado**)* | Biblioteca base de plantillas reutilizables y parametrizables | 85–90 % de los beats: tarjetas, crafting 3×3, contadores, rankings/tier lists, callouts, títulos, comparativas, listas, objetivos, mapas, calendarios, timers, badges. Auto-layout real (Flexbox/Grid), `data-var-text` / `data-var-src` / variables CSS, diffs legibles en Git y `check --json`. |
| **EffectCraft** *(`.ectemplate` / FX — **quirúrgico**)* | Piezas a medida para **momentos clave específicos** | Cuando **no exista** una plantilla en el catálogo que explique bien el beat, o cuando haga falta *compositing*/FX ópticos pesados (partículas 3D, `Directional Blur` real sobre footage, *color/glow* HDR sobre renders Blender). Puede partir de las referencias/plantillas existentes y adaptarse al momento puntual. |
| **FilmCraft** *(NLE)* | Montaje final | No abre `.ectemplate`/`.ecproj` ni HTML nativo; ambos motores entregan overlays con canal alfa (ProRes 4444 `.mov` o equivalente con alfa) + `sfx-cues`. |

> **Cero harness propio (`AGENTS.md` #1):** no construir servidor web, ni SQLite, ni motor JS propio fuera de HyperFrames. La "inteligencia" de selección vive en **un único archivo índice (`catalog.json`)** + las plantillas HTML/CSS/GSAP.

---

## 2. Referencias locales ya preparadas (`references/ccleaf/minecraft/`)

Verificado en disco el `2026-12-20`:

- **Total de carpetas:** `338` agrupadas en **`19` subcarpetas por mecánica de *display* / animación** (`01-pop-up-items/` … `19-transitions-physics-fx/`, sin `P0/P1`), con **`index.json`** actualizado (`folder`, `category_group`, `files.*`, **`0` stubs `NNN-item`**).
- **Todas (`338`)** incluyen:
  - `preview.mp4` — vista previa completa del ritmo, entradas, movimiento secundario y salida.
  - `thumb.mp4` — miniatura animada.
  - **`customizacion.md`** — resumen funcional + resolución/FPS/duración + categorías/tags + **tabla exacta de campos editables** (`Campo | Tipo | Valor por defecto`: textos, colores, imágenes/media, interruptores `on/off`).
- **`266` carpetas** incluyen además **`template.json`** — definición cruda del editor (`resolution`, `frame_rate`, `animation_length`, `json_data` con cada parámetro, tipo, rango/slider y valor por defecto). *(Las `72` carpetas `variant-*` tienen `preview.mp4`, `thumb.mp4` y `customizacion.md`, sin `template.json`.)*

### Cómo debe leer cada carpeta un agente que vaya a recrear una plantilla

1. **Leer primero `customizacion.md`:** identifica el propósito real del gráfico, su duración/FPS y **exactamente qué partes deben ser variables/editables** (incluyendo switches útiles como `Toggle Subtitle`, `Toggle Fog`, `Toggle Particles`, `Toggle Background`, `Toggle Outro` o **`Toggle Short Form`** para alternar `16:9` ↔ `9:16`, como aparece en `790-minecraft-foggy-item-display/customizacion.md`).
2. **Consultar `template.json` si faltan rangos o detalles** (ej. `min`/`max`/`step` de sliders, cantidad de jugadores/ítems configurable, nombres lógicos de capas).
3. **Ver `preview.mp4`** (en Antigravity/Gemini que lee video nativamente, o extrayendo 3–5 frames clave en otros agentes) para capturar **coreografía, *easing*, ritmo y jerarquía**.
4. **Aplicar filtro Anti-Slop del repo** al traducir a HyperFrames:
   - Usar nuestros tokens, tipografías (`assets/fonts/` o fuentes verificadas) y sprites reales (`RGBA` con `image-rendering: pixelated;`, nunca blur).
   - **No copiar colores de relleno violeta/neón** que vengan por defecto en algunas referencias (ej. `Accent Color: #e300ff` en `790`).
   - Reemplazar efectos pesados de After Effects por equivalentes limpios en CSS/GSAP: gradientes radiales, sombras multicapa, *light sweep* con `clip-path`, y partículas deterministas en `<canvas>` seeded (sin `Math.random()` no determinista ni `Date.now()`).
   - Respetar las reglas de **personajes estilo tráiler** (`Simple Rig`, cara solo 2D en textura; nunca `FancyFeet` ni `player_3d.png`).
5. **Gate obligatorio de assets vanilla y texturas faltantes (extraer primero con `tools/mc-assets.ps1`, NUNCA inventar ni dibujar a mano):**
   - **Detectar assets de Minecraft embebidos en el video:** si `preview.mp4` usa un elemento real de la UI/juego de Minecraft (barra XP, hotbar, corazones, armadura, toasts, slots, ítems, partículas o sonidos vanilla), **no lo imites con CSS/SVG**. Búscalo y extráelo primero desde la instalación local de Prism Launcher con `tools/mc-assets.ps1`:
     ```powershell
     .\tools\mc-assets.ps1 -Find 'gui/sprites/hud/experience_bar' -Kind texture
     .\tools\mc-assets.ps1 -Get 'gui/sprites/hud/experience_bar_(background|progress)$' -Kind texture -Out assets/hud-templates/_sprites/mc -Scale 8
     ```
   - Revisa también `assets/hud-templates/_sprites/`, `assets/texturepacks/BareBones/` y `MCprep_resources`.
   - Si después de buscar en local **sigue faltando** una textura específica (p. ej. un fondo custom o sprite no vanilla): **detente y pídesela al usuario**, indicando **qué textura/asset falta** y **qué carpeta/video de referencia** la necesita. **Prohibido** inventar/dibujar un reemplazo o descargarla de internet por cuenta propia.
6. **Gate de exclusión — rigs de personajes o mobs animados (fuera de HyperFrames):**
   - Si `preview.mp4` depende de **rigs 3D animados de personajes o mobs** (poses, ataques, caminatas, intros de equipo animadas en 3D), **no la construyas** en HyperFrames: márcala como `SKIPPED_NEEDS_RIG` y déjala aparte, porque requiere un flujo distinto (Blender `Simple Rig`, no HTML/CSS/GSAP). *(Si la plantilla solo tiene un slot de imagen estática intercambiable, sí puede hacerse en HyperFrames.)*
7. **Reglas de fidelidad visual aprendidas en auditoría (para no repetir errores):**
   - **Tipografía fiel al juego (`Minecraft` vs `Minecrafter`):** usa **`Minecraft` (`Bold` / `Regular`, `--hf-font-ui`) por defecto** para contadores (`+64`, `7`, `3`, `78%`), nametags, barras XP, objetivos, tooltips y stats. Reserva **`Minecrafter` (`--hf-font-display`) únicamente** para encabezados estilo logo de portada (`MINECRAFT`), nunca para cifras ni nametags (distorsiona `+`, `4`, `7` y añade cara de Creeper en la `A`).
   - **No temerle al Anti-Slop:** el anti-slop solo prohíbe los *bans* (violetas genéricos `#e300ff`, glow barato de SaaS, tarjetas anidadas, emojis, Inter/Geist). Mantén saturación viva, luz radial temática intensa, sombras duras potentes y escala real (`%` del frame fiel al original, tanto en `16:9` como en `9:16`).
   - **Cero elementos inventados:** no agregues rayas divisorias, badges `VS`, cajas `scrim` ni viñetas que no aparezcan en `preview.mp4`.
   - **Sin cadencia `C2` en UI ni ítems flotando:** `C2` es exclusiva para actuación de personajes/mobs; barras, contadores, texto e ítems flotantes corren a los FPS completos del proyecto.
   - **Verificación lado a lado obligatoria:** antes de dar una plantilla por lista, compara un frame al `~45%` del `preview.mp4` original contra `preview_16x9.png` y `preview_9x16.png`.

---

## 3. Arquitectura objetivo (3 piezas mínimas)

### Pieza 1 — Índice único para agentes: `assets/hud-templates/catalog.json` *(por crear)*
Cuando un agente planifique un episodio desde `script.md` + `transcript.json`, leerá **solo `catalog.json`** (bajo costo de tokens) para elegir qué plantilla encaja en cada beat (o dejar gameplay limpio si no aporta nada).

Esquema sugerido por entrada:

```json
{
  "id": "foggy-item-display",
  "source_ref": "references/ccleaf/minecraft/790-minecraft-foggy-item-display/",
  "engine": "hyperframes",
  "path": "assets/hud-templates/hf-foggy-item-display/",
  "family": "showcase",
  "aspect": ["16:9", "9:16"],
  "duration_s": 4.0,
  "when_to_use": "Revelar un ítem, bloque o hallazgo importante con impacto visual",
  "avoid_when": "Menciones rápidas de menos de 1.5 s o cuando ya hay otro overlay activo",
  "inputs": {
    "main_title": { "type": "string", "required": true },
    "subtitle": { "type": "string", "required": false },
    "main_media": { "type": "sprite_or_render", "required": true },
    "bg_media": { "type": "image", "required": false },
    "accent": { "type": "hex", "default": "#45F3FF" },
    "toggles": {
      "subtitle": true,
      "background": true,
      "fog": true,
      "particles": true,
      "outro": true,
      "short_form": false
    }
  },
  "sfx_cues": ["glitch_001.wav", "open_001.wav"],
  "preview": "preview_on_scene.png"
}
```

> **Clave de calidad:** `when_to_use` + `avoid_when` obligan al agente a elegir por pertinencia narrativa y no meter plantillas al azar.

### Pieza 2 — Base compartida HTML/CSS/GSAP *(por crear)*
Una única hoja/módulo base (`assets/hud-templates/_hf-base/`) para no duplicar estilos ni curvas:
- Tokens de paleta semántica (sin violetas ni glow excesivo), tipografía `@font-face` y `image-rendering: pixelated;`.
- Primitivas de movimiento reutilizables (alineadas con `mc-diorama-intro/SKILL.md`): `item-fountain`, `item-pop`, `item-arc`, *light sweep*, niebla/viñeta limpia, *scramble* determinista, `cadence` ([cadencia-variable.md](../references/cadencia-variable.md)) y toggles `data-toggle-*` / `short_form` (`1920×1080` ↔ `1080×1920`).
- Contrato de HyperFrames (`window.__timelines[...]`, `class="clip"`, `data-start`, `data-duration`, `data-var-text`, `data-var-src`, cero `Date.now()` / `Math.random()` sin semilla).

### Pieza 3 — Flujo por episodio *(cuando el catálogo esté operativo)*
1. Leer `script.md` + `transcript.json` (timestamps reales) + `assets/hud-templates/catalog.json`.
2. Para cada beat, decidir: **¿gameplay limpio, plantilla de `catalog.json` (HyperFrames), o pieza a medida en EffectCraft?**
3. Rellenar `inputs` con el contexto real del beat (textos cortos, sprites `RGBA`, color del bioma/tema, `short_form` según plataforma).
4. Validar con `npx hyperframes check --json` y snapshot visual (`preview_on_scene.png`) antes de renderizar.
5. Exportar overlay con canal alfa e importar a **FilmCraft** junto con sus `sfx_cues` (respetando regla #8 de `AGENTS.md`: bajar pitch en slow-mo).

---

## 4. Hoja de ruta (pendiente — sin ejecutar aún)

- [ ] **Fase 0 — Limpiar inconsistencias previas:** alinear líneas antiguas en `.agents/skills/mc-diorama-intro/SKILL.md` (aún menciona `FancyFeet` en línea 65 y `Silkscreen`/`VT323` en línea 79).
- [ ] **Fase 1 — Base compartida + `catalog.json` inicial:** crear `assets/hud-templates/_hf-base/` y el esquema `catalog.json` con los campos de personalización reales tomados de `customizacion.md` / `template.json`.
- [ ] **Fase 2 — Piloto de 2 plantillas en HyperFrames:** construir `item-showcase` (equivalente a `790`/`A1`) y `crafting-3x3` (`B1`) con `short_form` (`16:9` y `9:16`), validar con `check --json`, snapshot y comparar calidad/velocidad contra `A1`/`B1` v3 de EffectCraft.
- [ ] **Fase 3 — Priorizar y escalar por lotes:** seleccionar de las `266` referencias con `customizacion.md` cuáles valen realmente la pena (no convertir 338 sin filtro; agrupar duplicados/variantes en 1 plantilla con `variant` / `toggles`).
- [ ] **Fase 4 — Conectar al flujo de episodios:** instruir en `AGENTS.md` / `video-motion-graphics` la lectura obligatoria de `catalog.json` antes de crear overlays nuevos.

---

## 5. Estado actual real del repo (2026-12-20)

- **Listo y operativo hoy (`2026-12-21`):**
  - `assets/hud-templates/_hf-base/` + `assets/hud-templates/catalog.json` creados con **8 plantillas piloto en HyperFrames** (`16:9` y `9:16`).
  - `assets/hud-templates/` conserva además las 17 plantillas `.ectemplate` de EffectCraft (`A1`, `B1`, `C1` en Polish v3).
  - `references/ccleaf/minecraft/` tiene `338` carpetas en `19` grupos por mecánica de display + `index.json`.
  - `tools/mc-assets.ps1` verificado contra Minecraft local en Prism (`26.3`) para extraer sprites HUD/ítems/sonidos vanilla reales (`gui/sprites/hud/experience_bar_*`, `hotbar*`, `toast/*`, etc.).
  - Assets base de Blender tráiler listos (`Simple Rig`, `Simple Slim Rig`, `Bare Bones 1.4.12`, `Dynamic Sky v1.0.6`, `Mineways`).
- **Pendiente:**
  - Pulido final de assets vanilla y tipografía `Minecraft` vs `Minecrafter` en el lote de 8 (especialmente `hf-progress-xp-bar`, `hf-item-counter`, `hf-nametag-arrow`, `hf-minimal-objective`).
  - Escalar al siguiente lote de `references/ccleaf/minecraft/` (crafting 3×3, mapas, calendarios, carruseles, tooltips).
