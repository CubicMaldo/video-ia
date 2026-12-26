---
name: script-structure
description: Paso R del método SCRIPT. Construye episodes/<ep>/script.md sobre estructura probada según formato (Short / largo) y objetivo (entretenimiento, educación, venta web/SaaS) en la tabla de beats del proyecto.
---

# R — Run the structure

## Estructuras por duración

- **Short entretenimiento / animación faceless (sin rango fijo):** Hook 0–1 s · Setup mínimo (~15 %) · Escalada (~40 %) · Payoff (~45 %) → **«Comenta PALABRA» (≤ 2 s) escrito encima del remate y cortar en seco; a veces, en series, «Sigue para ver más»** (sin despedidas; un loop solo sirve si no añade 1–2 s muertos). En todos los formatos el video cierra con «Comenta PALABRA» (o, a veces, «Sigue para ver más»). Nunca usar CTAs manipulativos o *spammy* (*"dale like o te pasa X"*, política de interacción falsa de YouTube).
- **Short B2B / venta (15–90 s):** Hook 0–2 s · Problema/contexto ~15 % · Prueba real ~40 % · Solución ~35 % · CTA breve y directo (2–3 s).
- **Largo (5 min+):** Hook en `0–30 s` (**protocolo abajo**) · 3–5 capítulos (cada uno con re-hook) · CTA medio (suscripción o recurso) · Payoff · Outro hacia el siguiente video.

### Protocolo `0–30 s` (video largo)

El clic es solo la mitad: si los primeros 30 s explican cómo empezaste, pierdes al espectador antes del video real.
- **Prohibido setup obvio:** cero «descargué X, creé el mundo, me preparé, hoy vamos a ver…». Arranca dentro de la acción o mostrando el *payoff*/riesgo.
- **3 elementos obligatorios antes de `0:30`:** (1) **premisa exacta** prometida por el título/miniatura, (2) **qué está en juego (*stakes*)** si falla o qué cambia al avanzar, y (3) **progresión visible** (primer obstáculo, cambio o escalada real).
- **Cero segundos pasivos:** cada frase de la intro mueve al espectador hacia el siguiente momento interesante; todo contexto no indispensable va después o se corta.
- **CTA integrado, cero *"intermission"* tras el hook:** no cortes el flujo justo después del intro con una pausa para agradecer suscriptores o pedir likes/comentarios. Si pides suscripción o acción en largo, intégrala en una sola línea natural dentro de la historia (o al final).

## Adaptación por trabajo del video

- **Entretener / Lore:** conflicto → contexto mínimo → escalada *"pero / entonces"* → giro → payoff.
- **Enseñar / Técnico:** mito o duda → demo rápida → explicación por capas → prueba → conclusión accionable.
- **Vender webs / SaaS / B2B:** evidencia del problema real → diagnóstico sobrio (qué cuesta) → solución + prueba en pantalla (antes/después o demo real) → cómo funciona (máx. 3 pasos) → CTA único y honesto.

## Salida: `episodes/<ep>/script.md`

Una fila por beat (~2–4 s en hook, ~4–6 s en desarrollo; más respirado en demos B2B que requieran lectura):

`# | Tiempo est. | Visual (3D / Cámara / Screen Demo / EffectCraft / FigCraft) | Voz / Narración | SFX / Música`

- Voz: palabras simples, como se habla. Si el creador dio una nota de voz o borrador crudo (~45 s), conservar su vocabulario y giros propios en vez de reescribirlos con tono genérico de IA. Jerga solo si se explica en la misma línea.
- Ritmo de voz (**largo → corto → largo → corto**): no encadenes solo frases largas o la locución suena plana. Intercala frases cortas de **≤ 5 palabras** para romper la monotonía y marcar el ritmo de corte (p. ej. *"Vamos a verlo."*, *"Pero había un problema."*). *(Fuente: Gin Lee `@ginyboi`, inspirado en `@kallaway`, https://www.instagram.com/p/De0mgVbtXE-/, 2026-10-23.)*
  - Antes (todas largas): *"Is it possible to study for 24 hours in a public library? I first have to find a local library that opens for 24 hours. ... But the problem was all the libraries closed at 10pm."*
  - Después (con cortes ≤ 5 palabras): *"Is it possible to study for 24 hours in a public library? **Let's find out.** I first have to find a local library that opens for 24 hours. ... **But there was a problem.** All the libraries around me closed at 10pm."*
- Visual: concreto y producible (qué escena, qué pantalla, qué HUD/overlay). Sin "algo épico".
- Suma de palabras de Voz dentro de ±10 % del objetivo del brief.
- La tabla es el plan de edición: no dejes la columna Visual vacía.

Siguiente: `script-retention`.
