---
name: agency-style-sales
description: Dirección creativa y visual para vender páginas web, servicios de agencia y productos SaaS. Prioriza confianza, calma, claridad y prueba real sobre hype. Activar antes de diseñar plantillas, grabar a cámara o escribir guiones comerciales.
---

# Estilo Comercial (Webs & SaaS)

## Gate obligatorio antes de fijar estética

Revisa `references/` antes de cerrar paleta cromática, fuentes y templates.
- Si `references/` está vacío, **pide 2–3 referencias reales** (webs/videos B2B o SaaS que transmitan el nivel deseado) en vez de inventar estilos.
- **Referencias = *movement only*:** de un referente externo se extrae **física, curvas, ritmo y transiciones**, nunca se clona su paleta/look/copy encima de la marca del cliente.
- **Bootstrap de marca desde la web del cliente:** cuando el cliente ya tiene sitio real, extrae paleta, tipografía, logos y capturas reales hacia `.k { ... }` de `kit.css` (auditando contraste WCAG ≥ 4.5:1 / 3:1 y evitando caer en `Inter`/`Geist` si viola Anti-Slop).
- Prohibidos por defecto: gradientes violetas, bordes con glow, `Inter`/`Geist` sin justificación y exceso de emojis o shakes estilo meme. **Cero Higgsfield.**

## Líneas estéticas recomendadas (adaptadas de *FXJ Style Starter*)

- **Agencia web / B2B (servicios):** *Bold Captions* **en versión sobria** (tu cara + captions limpios sin saturar) o *Real Location / Documentary* (tú + demos reales de sitios).
- **SaaS / Tech & AI:** *Dark Tech* limpio o *Video Essay* (voz + demos reales de pantalla + UI motion preciso; tu cara opcional en hook y cierre).

## Reglas de fondo si grabas a cámara (6 reglas físicas)

1. **Distancia:** siéntate a **1.5–2 m** de la pared (distancia = desenfoque = profundidad).
2. **3 capas:** tú, un elemento intermedio (planta, lámpara) y pared trasera.
3. **Iluminación:** tu rostro debe ser **lo más brillante** del encuadre.
4. **1 luz práctica** atrás (lámpara cálida, LED discreto) aporta valor de producción inmediato.
5. **Color de acento:** repítelo una sola vez en el set (taza, libro o luz sutil).
6. **Nunca** grabes con una ventana brillante detrás de ti.

### Footage Check previo (antes de grabar un lote)
Pide un **snippet de 5–10 s** con la configuración real antes de grabar todo el episodio y evalúa con **1 veredicto + máx. 3 ajustes**:
1. Encuadre y aire superior (*headroom* equilibrado, ojos en tercio superior, sin cortar cabeza ni dejar medio cuadro vacío).
2. Luz en rostro (más luminoso que el fondo, tono de piel natural, sin reflejos quemados).
3. Audio de sala (sin eco metálico ni ventilador constante; probar `voice-clean.py --check`).
4. Separación y contraste (ropa/sujeto contrastan con el fondo y respetan las zonas seguras de subtítulos).

## Tokens base del sistema (reemplazar por marca del cliente dentro de `.k { ... }`)

Validados contra las `34` referencias de `references/` y detallados en [`references/agency-animation-patterns.md`](../../../references/agency-animation-patterns.md) y [`docs/PIEZAS.md`](../../../docs/PIEZAS.md):

- **Paleta base (3 roles fijos — fondo oscuro/claro, texto, 1 acento):**
  - Default Agencia: `#18191B` (asfalto) / `#F4F3F0` (papel claro) · `#F2EFEA` / `#161513` (tinta) · `#E0401F` (señal)
  - Ejemplo marca propia (Candela v3): `#121110` / `#F4F3F0` · `#F2EFEA` / `#161513` · `#E3884A` (brasa) + `#7FAE90` (solo `✓`)
- **Tipografía (2 fuentes OFL locales en `assets/fonts/`):** `Bricolage Grotesque` (display, stretch óptico) + `JetBrains Mono` (solo datos `tabular-nums`, horas, coordenadas, ticks y scrubber).
- **Cadencia y formato:** **`60 fps`** en UI motion puro (`0–3` cortes duros por `20 s`), curvas `AM.ease.expo` / `AM.ease.travel` / `AM.ease.whip`, loudness final `-14.0 LUFS ± 0.3` / `≤ -1.5 dBTP`.
- **Formato de primer frame (reconocible en `< 2 s` sin sonido):** escena real, conflicto concreto o dispositivo/mapa en movimiento desde el frame `0`, con el objeto héroe visible (nunca diapositiva de título sobre negro vacío).

## Gate obligatorio de acabado v3

Lee [`docs/WORKFLOW.md`](../../../docs/WORKFLOW.md) y [`references/agency-animation-patterns.md`](../../../references/agency-animation-patterns.md) antes de diseñar cualquier escena: prohibidas escenas de solo cajas planas sobre fondo liso (usa `.am-stage`, `.am-grain`, `.am-device` con `perspective`, `.am-cursor` + `AM.cursorArc` y continuidad de movimiento entre beats).
