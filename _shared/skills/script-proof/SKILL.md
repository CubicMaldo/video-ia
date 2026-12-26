---
name: script-proof
description: Paso P del método SCRIPT. Pule el guion para que suene hablado (con humanizer) y ejecuta el Fact Check de 3 pasadas (extraer afirmaciones, verificar con fuentes, test del escéptico) con tabla de banderas rojas. Universal para cualquier canal.
---

# P — Polish & proof

Pulir hace que suene bien; no lo hace verdadero. Hazlo en este orden.

## 1. Polish

- Ajusta el tono pedido en el brief y recorta al conteo objetivo sin perder la historia.
- Lee cada línea mentalmente en voz alta; arregla trabalenguas y frases más largas que un respiro.
- Revisa el ritmo (`script-structure`): si varias frases seguidas son largas, intercala una frase corta de ≤ 5 palabras para sostener el patrón largo → corto.
- Conserva el hook palabra por palabra salvo que haya uno más fuerte.
- Aplica `humanizer` para eliminar giros robóticos o de IA (contrastes "no es X, es Y", cierres dramáticos vacíos, triadas forzadas, lenguaje vendedor inflado).

## 2. Fact check (3 pasadas, con búsqueda web o evidencia local)

**Pasada 1 — Extraer:** tabla `Afirmación | Tipo (nombre, fecha, número, cita, ranking, métrica, "primero") | Seguridad (alta/media/baja) | ¿Puede cambiar? (sí/no)`. Incluye lo que está en el hook y en el texto en pantalla.

**Pasada 2 — Verificar:** por afirmación: mejor fuente (oficial primero: docs/changelog/wiki oficial, analytics reales, caso verificable; luego medios fiables), fecha de la fuente, enlace o evidencia, veredicto `CONFIRMADO / REFORMULAR / FALSO / NO VERIFICABLE`, y reescritura segura si no es CONFIRMADO.

**Pasada 3 — Escéptico:** actúa como el comentarista o comprador más desconfiado; encuentra cada línea con "bueno, en realidad…" (exageración, falta de contexto, dato obsoleto, cita falsa, cuentas mal, promesa de ventas sin sustento) y reescríbela defendible pero punchy.

Guarda el resultado en `episodes/<ep>/facts.md` (tabla + enlaces/evidencia) para responder comentarios u objeciones.

## Banderas rojas

| Línea | Riesgo | Alternativa |
| :-- | :-- | :-- |
| "el más grande / el mejor" | los rankings cambian | "fue el primero en…" / cita criterio concreto |
| "funciona en la última versión" | los updates rompen mecánicas/APIs | indica versión exacta probada |
| "siempre / nunca / imposible / garantizado" | un contraejemplo y pierdes credibilidad | "en nuestras pruebas…" / condición real |
| Cita famosa | mal atribuida | fuente original o parafrasea |
| "El 90 % de negocios / jugadores…" | estadística inventada | número real con fuente |
| "Triplica tus ventas / clientes" | promesa comercial sin respaldo | mostrar caso real o hipótesis acotada |

## 3. Checklist final

- [ ] Hook funciona como texto sin sonido
- [ ] Palabras de Voz a ±10 % del objetivo
- [ ] Ninguna frase pasa de un respiro
- [ ] Ritmo largo → corto (intercala frases de ≤ 5 palabras entre tramos largos)
- [ ] Cada número, fecha y promesa verificado en `facts.md`
- [ ] Afirmaciones en presente siguen siendo ciertas hoy
- [ ] CTA es una sola línea clara

Siguiente: voz/TTS y `video-pacing-edit`.
