---
name: agency-screen-demo
description: Flujo para grabar, estructurar y animar demos reales de páginas web y SaaS (auditorías, antes/después, casos de estudio) usando HyperFrames (motion-kit v4 + catálogo), EffectCraft, FigCraft y FilmCraft. Activar al producir visuales de producto o cliente.
---

# Demos de Webs y SaaS (Pantalla + UI Motion)

## División de motores (todos de primera clase)

- **HyperFrames (`motion-kit` v4 + `catalog` 452 moves @ `60 fps`):** demos de interfaz reconstruidas en HTML, mapas reales, auditorías (`before-after-wipe`), gráficas (`data-chart`, `animated-bar-chart`) y dispositivos (`browser-device-stage`, `vfx-iphone-device`, `lunetta`).
- **EffectCraft (`effectcraft` MCP / `.ectemplate`):** zooms suaves sobre grabaciones reales de pantalla, planos *hero* con motion blur óptico, cámara 3D, reflejos físicos y compositing avanzado.
- **FigCraft (`figcraft` MCP):** layouts estáticos, comparativas antes/después limpias y miniaturas antes de animar.
- **FilmCraft (`filmcraft` MCP + `montaje.py`):** timeline editable cuando haya voz grabada, talking-head, B-roll o combinación de clips HyperFrames + EffectCraft + grabaciones reales.

## Reglas para vender con pantalla real

1. **Muestra producto real desde el segundo 0–3:** evita diapositivas genéricas de texto. Abre con la página real, el bug/fricción o el resultado final en movimiento.
2. **Un solo trabajo por visual (*One Job Rule*):**
   - `Prove it` → **siempre captura, grabación real, mapa real o medición verificada** (nunca mockup ni resultado inventado).
   - `Show the contrast` → antes/después a la misma escala con una sola métrica protagonista.
   - `Set the feeling` → foto real licenciada (`sources.txt`) o capa *hero* 3D solo si aporta al relato.
   - `Just me / Just copy` → aire limpio sin gráficos extra en líneas puente y en el cierre CTA.
3. **Una sola cosa se mueve por golpe:** evita disparar cámara (`AM.cameraMove`), cambio de pill (`AM.pillSwap`), toast (`AM.toast`) y texto compitiendo en el mismo segundo. Si se ve recargado o genérico, **añade reglas, no efectos**.
4. **Zooms con intención:** usa zooms suaves (`AM.ease.expo` en HyperFrames o curvas `ease-out` / `ease-in-out` en EffectCraft) solo hacia lo que el ojo debe leer (CTA, formulario, tiempo de carga, jerarquía visual). Nada de cámara mareada.
5. **Legibilidad primero y cero estancamiento:** en B2B deja **2–4 s de lectura** en tablas, código o demos clave — pero mantén deriva sutil, foco guiado (`AM.focusLoupe`) o progreso vivo para no disparar `freezedetect` (> `0.8 s`) ni dejar > `3 s` estancados cambiando solo un label diminuto ilegible en móvil.
6. **Prueba verificable:** toda métrica mostrada (Lighthouse, conversión, velocidad, clientes) vive en `episodes/<ep>/facts.md` (`script-proof`). Cifras de demostración siempre rotuladas (`DEMO · ...`).
7. **Cierre limpio sin cola muerta:** termina mostrando la acción exacta (link, demo, auditoría) en un frame despejado sin saturar con 4 botones distintos y corta a ≤ `0.5 s` de la última palabra/golpe.
8. **Estándar v3 (`motion-kit` @ `60 fps` / EffectCraft):** revisa [`docs/PIEZAS.md`](../../../docs/PIEZAS.md) y [`references/agency-animation-patterns.md`](../../../references/agency-animation-patterns.md) antes de construir nada desde cero (`.am-device`, `.am-cursor` + `AM.cursorArc`, `AM.morphPill`, `AM.cameraWhip`, `.am-scrub`, catálogo local de HyperFrames y `.ectemplate` de EffectCraft). Prohibidos discos planos como dedo y **cero Higgsfield**.
