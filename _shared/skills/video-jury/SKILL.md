---
name: video-jury
description: Auditoría de calidad basada en evidencia antes de aprobar cualquier video exportado (Minecraft, agencia web, SaaS u otros nichos). Evalúa report.json, contact-sheet.jpg, hook, legibilidad, tono de marca y audio.
---

# Video Jury (QA basado en evidencia)

Nunca aprobar un video por "intuición" ni mirando solo el timeline: evaluar **el `.mp4` exportado real**.

## Reglas de jurado ciego (transferidas de `jury`)
- **Evalúa la pantalla, no la intención:** juzga únicamente con `report.json`, `contact-sheet.jpg` y el `.mp4` exportado (sin excusarte en notas de diseño ni guion; si es posible, en un subagente fresco que no haya construido el episodio).
- **Sin evidencia no hay puntos:** cada observación cita timestamp exacto o campo de `report.json` y propone el arreglo concreto (p. ej. `"00:14: título muy pegado al borde superior; bajar 40 px"`, nunca `"mejorar composición"`).
- **Re-auditoría sin anclaje:** al re-evaluar tras aplicar correcciones, no muestres el veredicto ni puntajes anteriores.
- **Test del póster:** al mirar cuadros sueltos del `contact-sheet.jpg`, cada escena clave debe sostenerse como imagen estática y sentirse reconocible del canal.

## Evidencia mínima

1. `qa/report.json` generado por `tools/qa-export.ps1` (o por `tools/render-episode.ps1`): `verdict` (PASS / REVIEW / FAIL), `failures`, `warnings`, resolución, FPS, duración, LUFS, True Peak, LRA, silencios, tramos negros e imágenes congeladas, todos con su tramo en segundos.
2. `qa/contact-sheet.jpg` inspeccionado visualmente; cada cuadro lleva su timestamp para citarlo.
3. En proyectos HyperFrames: salida de `node _shared/tools/hf-check.mjs <motion>` (solapes, zona segura, texto ilegible, tramos muertos, primer frame vacío).
4. `credits.txt` del episodio si algún SFX tiene licencia BY: la atribución tiene que ir en la publicación.
5. Revisión puntual de los **primeros 30 s** (hook) y del **cierre / payoff / CTA**.

## Checklist universal

| Área | Criterio | Estado |
| :--- | :--- | :--- |
| **Hook (0–2 s / 0–30 s)** | Primer frame reconocible, promesa clara sin relleno, ritmo acorde al nicho | Pasa / Ajustar |
| **Pacing y retención** | Sin silencios muertos involuntarios, sin tramos planos demasiado largos | Pasa / Ajustar |
| **Legibilidad** | Contraste alto, márgenes seguros, máx. 2 fuentes / 3 colores respetados | Pasa / Ajustar |
| **Adecuación al objetivo** | Entretenimiento con energía, educación con claridad, venta con confianza y prueba real | Pasa / Ajustar |
| **Anti-Slop (`impeccable`)** | Cumple `video-ia\_shared\IMPECCABLE-VIDEO-FLOOR.md` (`..\_shared\IMPECCABLE-VIDEO-FLOOR.md`): sin *kicker/eyebrow*, sin tarjetas anidadas, sin barra lateral de color, sin halos offset 0, sin emojis como íconos, sin fuentes genéricas no justificadas, contraste ≥ 4.5:1 / 3:1 y coherente con `references/` | Pasa / Ajustar |
| **Audio** | Cercano a -14 LUFS, True Peak ≤ -1.0 dBTP, voz clara por encima de música y SFX | Pasa / Ajustar |
| **Primer frame** | El frame 0 ya muestra el título o la imagen clave (es la miniatura en redes) | Pasa / Ajustar |
| **Encuadre completo** | En vertical se usa todo el 9:16: fondo y decoración llegan a los bordes; solo el texto se queda en la zona segura | Pasa / Ajustar |
| **Solapes y recortes** | Ningún texto o botón se pisa con otro salvo que sea intencional (popup, scrim). Si hay *cutout*/rotoscopia, ningún *prop* clave (barra, producto, herramienta) desapareció en ningún cuadro | Pasa / Ajustar |
| **Diseño de sonido** | Sin lecho en bucle ni el mismo SFX repitiéndose todo el video; cada sonido responde a una acción visible; colas largas para cubrir silencios | Pasa / Ajustar |
| **Técnico** | Sin frames negros involuntarios, resolución/FPS correctos, duración esperada | Pasa / Ajustar |

## Salida esperada

1. Si `report.json` trae `verdict: FAIL`, el video no se aprueba: es P0 automático.
2. Veredicto directo: **Aprobado para publicar** o **Requiere cambios**.
3. Lista priorizada (**P0** bloqueante, **P1** mejora fuerte, **P2** pulido) citando timestamp o cuadro exacto del `contact-sheet.jpg` / `report.json`.
