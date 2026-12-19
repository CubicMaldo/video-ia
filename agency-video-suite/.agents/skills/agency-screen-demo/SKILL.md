---
name: agency-screen-demo
description: Flujo para grabar, estructurar y animar demos reales de páginas web y SaaS (auditorías, antes/después, casos de estudio) usando FigCraft, EffectCraft y FilmCraft en vivo. Activar al producir visuales de producto o cliente.
---

# Demos de Webs y SaaS (Pantalla + UI Motion)

## Reglas para vender con pantalla real

1. **Muestra producto real desde el segundo 0–3:** evita diapositivas genéricas de texto. Abre con la página real, el bug/fricción o el resultado final.
2. **Zooms con intención:** usa zooms suaves (`ease-in-out`) en **EffectCraft** solo hacia lo que el ojo debe leer (CTA, formulario, tiempo de carga, jerarquía visual). Nada de cámara mareada.
3. **Comparativas antes / después:** compón el layout estático en **FigCraft** (etiquetas claras, espaciado uniforme $X = X$, una sola métrica protagonista) y anímalo en **EffectCraft**.
4. **Legibilidad primero:** en B2B, deja **2–4 s extra de respiro** cuando muestres una tabla, código o demo clave para que el comprador alcance a entenderla.
5. **Prueba verificable:** toda métrica mostrada (Lighthouse, conversión, velocidad, clientes) debe estar anotada en `episodes/<ep>/facts.md` (`script-proof`).
6. **Cierre limpio:** termina mostrando la acción exacta (link, demo, auditoría) en un frame despejado sin saturar con 4 botones distintos.
