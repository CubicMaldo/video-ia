# Guion y Plan Visual — test-01 (sin voz: el texto en pantalla es el guion)

Composición HyperFrames en `motion/`. Escenas: `hook` (0–2.6) · `audit` (2.6–19.2) · `payoff` (19.2–23.0).
Barra de progreso de 3 tramos (0 s · 1 s · 2 s · 3 s) arriba: cada error "gasta" un segundo del primer vistazo.

| # | Tiempo | Visual (HyperFrames: tipografía cinética / UI motion) | Texto en pantalla | SFX | Interrupción (`script-retention`) |
| :- | :-- | :-- | :-- | :-- | :-- |
| 1 | 0:00–0:02.6 | Frame 0 ya con «3» gigante en acento. Palabras entran con blur→0 (0.07 s entre palabras). Contador mono 0,0→3,0 s. | **3 errores** / que tu cliente ve / en los primeros **3 segundos** | tick por palabra (0.25 / 0.55 / 0.95) · impacto seco al cerrar en 2.25 | Hook visual sin audio |
| 2 | 0:02.6–0:04.2 | Whip vertical: la tarjeta de landing sube y asienta (expo.out). Etiqueta mono «EJEMPLO FICTICIO». Barra de 3 tramos aparece. | EJEMPLO FICTICIO | whoosh al subir la tarjeta | Cambio visual (nuevo plano) |
| 3 | 0:04.2–0:06.8 | Tramo 1 se llena en rojo. Título «01» entra. Subrayado rojo tacha el titular vago de la tarjeta; chip «¿Qué venden?» hace pop. | **01** No se entiende qué vendes | click al tramo · pop en chip | Revelación del error |
| 4 | 0:06.8–0:09.0 | Titular vago sale con blur; entra «Diseño web para clínicas dentales» + check. | (antes/después en la tarjeta) | whoosh corto + click | Antes/después |
| 5 | 0:09.0–0:11.6 | Tramo 2 rojo. «02» entra. 5 botones aparecen uno a uno en la tarjeta. | **02** Cinco botones, ninguna decisión | 5 pops escalonados (2 tomas alternas) | Escalada visual |
| 6 | 0:11.6–0:14.0 | 4 botones colapsan; queda «Pedir presupuesto» relleno en acento. | (tarjeta) | whoosh de colapso + click | Antes/después |
| 7 | 0:14.0–0:16.8 | Tramo 3 rojo. «03» entra. Popup sube y tapa la oferta, sombra dura sin glow. | **03** Un popup tapa la oferta | whoosh + impacto suave al cubrir | Golpe de sonido + giro |
| 8 | 0:16.8–0:19.2 | Nota de fuente en mono. Popup se cierra (click en la ×) y baja a banner en línea. | Google pide no tapar el contenido con popups intrusivos. — Search Central | click en la × · whoosh suave | Prueba verificable |
| 9 | 0:19.2–0:21.0 | Fondo tinta (colour flood). Checklist de 3 líneas, cada casilla se marca. | ¿Se entiende qué vendes? / ¿Hay un solo botón principal? / ¿Se ve sin nada encima? | riser bajo 19.2→21.0 · tick por casilla | Re-hook / payoff |
| 10 | 0:21.0–0:23.0 | CTA entra palabra a palabra y queda quieto ≥ 2 s. | Abre tu landing en el móvil. **¿Pasa las 3?** | impacto al aterrizar el CTA (21.0) | CTA |

**Palabras en pantalla:** hook 9 · etiqueta 2 · títulos de error 15 · fuente 12 · checklist 14 · CTA 8 = **60** (objetivo 55 ±10 % → dentro).

## Pasada de retención (`script-retention`, Short B2B: 1 interrupción cada 6–10 s)

| Punto | ¿Me iría? | Arreglo aplicado |
| :-- | :-- | :-- |
| 0:02–0:04 | Sí: tras el hook no hay contenido nuevo | Whip de la tarjeta + barra de 3 tramos que anuncia el recorrido |
| 0:06–0:09 | Riesgo: el error 1 es solo texto | Antes/después en la propia tarjeta en vez de explicar |
| 0:14–0:19 | Riesgo: tercer patrón igual | Cambia el mecanismo: un objeto (popup) invade la tarjeta + fuente real |
| 0:19 | Riesgo de cierre plano | Colour flood a tinta + checklist que marca, riser hacia el CTA |
Intervalo máximo sin cambio visual: ~2.6 s.
