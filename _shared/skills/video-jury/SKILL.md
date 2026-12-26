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
2. En piezas de *motion* / *launch*: salida de `python ..\_shared\tools\tempo.py <video.mp4> --tail 1.2` (`median_area`, `%` con `< 1 %`, `quiet_runs` y los 2 tramos más flojos comparados contra `strongest`).
3. `qa/contact-sheet.jpg` inspeccionado visualmente; cada cuadro lleva su timestamp para citarlo.
4. En proyectos HyperFrames: salida de `node _shared/tools/hf-check.mjs <motion>` (solapes, zona segura, texto ilegible, tramos muertos, primer frame vacío).
5. `credits.txt` del episodio si algún SFX tiene licencia BY: la atribución tiene que ir en la publicación.
6. Revisión puntual de los **primeros 30 s** (hook) y del **cierre / payoff / CTA**.
7. Movimiento: en Antigravity, Gemini revisa el `.mp4` y cita el segundo exacto de cada fallo. En Claude Code no se ve el movimiento: usa cuadros clave, `tempo.py` y `report.json`, y dilo en el veredicto. El audio se juzga con las medidas de `report.json` en los dos.

## Checklist universal

| Área | Criterio | Estado |
| :--- | :--- | :--- |
| **Hook (0–2 s / 0–30 s)** | Primer frame reconocible, promesa clara sin relleno, ritmo acorde al nicho | Pasa / Ajustar |
| **Pacing y retención** | Sin silencios muertos involuntarios, sin **estancamiento visual > 3 s** (mismo fondo/sujeto cambiando solo una etiqueta diminuta ilegible en móvil, aunque `freezedetect` dé `0`) y sin cola muerta **> 0,5 s** tras la última palabra/remate (salvo pausa dramática explícita) | Pasa / Ajustar |
| **Legibilidad** | Contraste alto, márgenes seguros (en 9:16, **cero texto clave en el 20 % inferior** de UI de Reels/Shorts), máx. 2 fuentes / 3 colores respetados | Pasa / Ajustar |
| **Adecuación al objetivo** | Entretenimiento con energía, educación con claridad, venta con confianza y prueba real | Pasa / Ajustar |
| **Anti-Slop (`impeccable`)** | Cumple `video-ia\_shared\IMPECCABLE-VIDEO-FLOOR.md` (`..\_shared\IMPECCABLE-VIDEO-FLOOR.md`): sin *kicker/eyebrow*, sin tarjetas anidadas, sin barra lateral de color, sin halos offset 0, sin emojis como íconos, sin fuentes genéricas no justificadas, contraste ≥ 4.5:1 / 3:1 y coherente con `references/` | Pasa / Ajustar |
| **Audio** | Cercano a -14 LUFS, True Peak ≤ -1.0 dBTP, voz clara por encima de música y SFX | Pasa / Ajustar |
| **Primer frame y `0,0 s`** | El frame 0–1 s pasa el **test sin sonido** (muestra ya el conflicto, lo raro o la imagen clave), tiene movimiento desde el frame 1 y **cero aire muerto antes de la primera palabra** salvo impacto visual/sonoro inmediato | Pasa / Ajustar |
| **Encuadre completo** | En vertical se usa todo el 9:16: fondo y decoración llegan a los bordes; solo el texto se queda en la zona segura | Pasa / Ajustar |
| **Solapes y recortes** | Ningún texto o botón se pisa con otro salvo que sea intencional (popup, scrim). Si hay *cutout*/rotoscopia, ningún *prop* clave (barra, producto, herramienta) desapareció en ningún cuadro | Pasa / Ajustar |
| **Diseño de sonido** | Sin lecho en bucle ni el mismo SFX repitiéndose todo el video; cada sonido responde a una acción visible; colas largas para cubrir silencios | Pasa / Ajustar |
| **Técnico** | Sin frames negros involuntarios, resolución/FPS correctos, duración esperada | Pasa / Ajustar |

## Salida esperada (compacta, igual en Claude Code y Antigravity)

1. Si `report.json` trae `verdict: FAIL`, el video no se aprueba: es P0 automático.
2. **Formato corto arriba:** **1 veredicto** (**Aprobado para publicar** o **Requiere cambios**) + **cifras clave** (`LUFS`, `dBTP`, `fps`, congelados, negros).
3. **Máximo 3 arreglos priorizados** (**P0** bloqueante, **P1** mejora fuerte, **P2** pulido) citando timestamp o cuadro exacto de `contact-sheet.jpg` / `report.json` — más una línea con cualquier decisión no consultada o regla doblada. Si hay más de 3 hallazgos, deja los 3 que más mueven la aguja primero.
4. **Vista visual opcional (`qa/review.html`, agnóstica al agente):** cuando el usuario pida revisar cortes, portada o hallazgos sin muro de texto, genera un único HTML local autocontenido (funciona desde Claude Code, Antigravity o cualquier navegador) con: 1 veredicto arriba + máx. 3 fixes con timestamp, el video/`contact-sheet.jpg` al centro, cortes propuestos visibles y tachados (reversibles) si aplica, previsualización de portada recortada en grilla `3:4`, y **1 botón** para copiar la lista de arreglos.
