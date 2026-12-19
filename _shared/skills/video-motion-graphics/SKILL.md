---
name: video-motion-graphics
description: Diseño y animación de HUDs, contadores, mapas, callouts, mockups y tipografía cinética en ArtCraft FigCraft y EffectCraft (modo GUI en vivo vía MCP). Universal para cualquier canal/nicho.
---

# Motion Graphics en FigCraft y EffectCraft (GUI en vivo)

## División de herramientas

- **FigCraft (`figcraft` MCP):** composición estática y validación antes de animar (plates de HUD, tarjetas, comparativas antes/después, mockups UI, mapas base, miniaturas, moodboard de `references/`).
- **EffectCraft (`effectcraft` MCP `--bridge 9877`):** animación, keyframes, curvas de *easing*, *motion blur*, compositing y export (MP4 o PNG/ProRes con canal alfa).

## Reglas universales de calidad (Anti-Slop)

Lee y cumple `video-ia\_shared\IMPECCABLE-VIDEO-FLOOR.md` (`..\_shared\IMPECCABLE-VIDEO-FLOOR.md` desde cualquier suite) **antes** de diseñar o animar (bans: sin *kicker/eyebrow*, sin símbolos cargados; estructura/superficie, contraste WCAG, tipografía, carga cognitiva ≤ 4 y física de motion).

1. **Referencia + tokens antes de diseñar:** consultar el skill de estilo propio del proyecto y `references/`. Nada de gradientes violetas ni glows baratos por defecto.
2. **Regla de marca del canal:** respetar las **2 fuentes fijas** (Display + cuerpo/tabular para cifras) y **3 colores fijos** (fondo, texto, 1 acento) del proyecto.
3. **Espaciado y legibilidad:** márgenes seguros, espaciado uniforme ($X = X$) y contraste alto. En tipografía cinética, bloques cortos (~3–5 palabras por golpe).
4. **Movimiento con física real:**
   - Nada de keyframes lineales en UI/texto: usar `ease-out` rápido al entrar y `ease-in-out` suave al transicionar.
   - Micro-drift sutil en elementos estáticos que permanezcan > 2 s.
   - Ajustar energía a la audiencia: *ágil/punchy* para entretenimiento; *sobrio/preciso* para vender webs/SaaS.
5. **Reutilización:** guardar plantillas aprobadas en `assets/hud-templates/` (en EffectCraft usar `.ectemplate` con `--values V.json` cuando aplique) en lugar de rehacerlas desde cero.
6. **Backup previo:** antes de mutaciones grandes, ejecutar `tools/backup-scene.ps1 -Path <archivo>`.
