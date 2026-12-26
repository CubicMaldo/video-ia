# Brief del Proyecto — Agency Video Suite (Webs & SaaS)

## Objetivo

Producir videos de alta confianza y buena factura visual para **vender páginas web (agencia/freelance) y productos SaaS**, combinando el núcleo compartido `..\_shared\` con un stack de primera clase sin harness propio:
- **HyperFrames (`motion-kit` v4 + catálogo local)** a `60 fps` para UI motion programático, demos HTML, mapas reales, auditorías y gráficas.
- **EffectCraft** (`effectcraft` MCP / `.ectemplate`) para planos *hero*, motion blur óptico, cámara 3D, compositing avanzado o piezas completas de motion.
- **FilmCraft** (`filmcraft` MCP + `montaje.py`) para **timeline editable** (voz grabada, talking-head, B-roll, capas sueltas de SFX, subtítulos y ensamblaje híbrido).
- **FigCraft** (`figcraft` MCP) para diseño estático, comparativas y miniaturas.

*(Sin Blender por defecto salvo exigencia explícita de un objeto 3D físico; cero Higgsfield.)*

## Formatos objetivo

1. **Auditorías / rediseños antes-y-después (Short 20–60 s o 3–5 min):** mostrar una web real fallando, diagnosticar 2–3 errores concretos y enseñar el resultado corregido (`test-01`, `before-after-wipe`).
2. **Demos y lanzamientos de SaaS / apps (15–60 s o 3–6 min):** UI motion real a `60 fps` (`candela-promo-v2`) o voz sobre capturas reales de la app (*Dark Tech* / *Apple-grade light UI*), con zooms limpios y callouts verificados en `facts.md`.
3. **Talking head sobrio (opcional para B2B):** tú a cámara en hook/cierre o video completo (*Bold Captions* limpio o *Real Location*), pasando el **Footage Check** y las 6 reglas de fondo de `agency-style-sales`, editado en **FilmCraft**.

## Marco editorial

- **Audiencia:** dueños de negocio, clientes potenciales y founders (decisión racional → calma, claridad, prueba real).
- **Reglas de consistencia:** **1 estilo × 10 videos**, **máx. 2 fuentes fijas**, **máx. 3 colores fijos** (fondo + texto + 1 acento), misma lógica de primer frame en silencio, **1 movimiento protagonista por golpe** y **hook > estilo**.
- **Anti-Slop:** cumplir [`../../_shared/IMPECCABLE-VIDEO-FLOOR.md`](../../_shared/IMPECCABLE-VIDEO-FLOOR.md). El acabado del video debe verse al nivel de las webs/SaaS que vendes.

## Estado de la base de la suite

- [x] **Referencias reales en `references/`:** 8 creadores, 34 Reels de Instagram medidos (`68` spritesheets + `analysis.csv`), sintetizados en [`../references/agency-animation-patterns.md`](../references/agency-animation-patterns.md).
- [x] **Identidad base fija (sobreescribible por cliente en `.k { ... }`):** `Bricolage Grotesque` + `JetBrains Mono` (OFL locales en `assets/fonts/`), `#18191B` / `#F4F3F0` + `#E0401F`, librería `motion-kit` v4 (`window.AM`) en [`PIEZAS.md`](PIEZAS.md).
- [ ] **Estilo de subtítulos propio de la suite:** definir `assets/subtitulos.json` antes del primer episodio hablado en FilmCraft.
- [ ] **Plantillas `.ectemplate` de EffectCraft (`assets/hud-templates/effectcraft/`):** crear las primeras 2–3 plantillas reutilizables (p. ej. *Device Hero Tilt*, *Screen Zoom Callout*, *Before/After Split*) al producir el primer episodio que use EffectCraft.
