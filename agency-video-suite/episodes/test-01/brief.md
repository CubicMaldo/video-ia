# Brief del Episodio (Webs & SaaS) — test-01 (piloto)

- **Título provisional:** 3 errores que tu cliente ve en los primeros 3 segundos
- **Nicho / canal:** Agencia web (venta de landings y rediseños)
- **Trabajo del video:** `Enseñar (autoridad)` con salida a `Vender (web)`
- **Plataforma:** Shorts / Reels / TikTok, vertical 1080×1920 @ 30 fps
- **Formato / Duración / Palabras objetivo (`script-brief`):** piloto faceless sin voz ni footage: tipografía cinética + UI motion + SFX. 23 s.
  Sin voz el conteo de `script-brief` (2.3–2.5 pal/s) se aplica a **texto en pantalla**: lectura ≈ 0.5 s + 0.3 s por palabra por bloque.
  **Palabras objetivo: 55 en pantalla (±10 %)** → real: 60 (ver `script.md`).
- **Audiencia (qué problema le cuesta dinero o tiempo):** dueños de pequeño negocio y founders con una landing propia; pagan tráfico o publican en redes y la visita no entiende la oferta al primer vistazo.
- **Tono:** sobrio, directo, sin hype ni cifras de gurú.
- **Tema (una idea):** lo que se ve en el primer pantallazo móvil decide si alguien sigue leyendo.
- **Debe incluir:** 3 ejemplos visuales concretos y reproducibles (título vago, 5 botones, popup encima de la oferta) con su versión corregida; una referencia verificable (guía de Google Search Central sobre popups intrusivos). Cero estadísticas.
- **Objetivo:** guardados y comentarios ("la mía falla en la 2").
- **Hook elegido (`script-hooks`):** «3 errores que tu cliente ve en los primeros 3 segundos» — se entiende sin audio.
- **Prueba real en pantalla:** maqueta de landing **ficticia rotulada como tal**, con antes/después de cada error.
- **CTA único (1 línea):** «Abre tu landing en el móvil. ¿Pasa las 3?»

## Identidad fija del piloto (pendiente de validar con `references/`, hoy vacío)

- Fuentes (2, OFL locales en `assets/fonts/`): **Bricolage Grotesque** (display) + **JetBrains Mono** (UI, etiquetas, contador).
- Colores (3): fondo grafito `#202326` · tiza `#EFF1F3` (texto y superficies UI) · acento señal `#E0401F` (solo error/acción). v1 usaba papel `#EEEBE4`: descartado por ser el crema por defecto.
- Componentes: `assets/hud-templates/agency-kit/` (`kit.css` + showcase). Patrón visual: lienzo de herramienta de diseño (reglas, retícula de puntos, marcas de corte, redlines numerados).
- Primer frame: «3 errores» gigante + cronómetro circular `0,0 s` sobre grafito con reglas.

## Hooks (`script-hooks`)

| # | Estilo | Hook (<12 palabras) |
| :- | :-- | :-- |
| 1 | Error | 3 errores que tu cliente ve en los primeros 3 segundos |
| 2 | Contraste | Misma landing, otro título: ahora se entiende qué vendes |
| 3 | Número de choque | 3 segundos, 3 errores, una sola pantalla |
| 4 | Secreto | Lo primero que ve tu cliente no es tu oferta |
| 5 | Promesa | En 20 segundos revisas tu landing con 3 preguntas |
| 6 | Bucle abierto | Esta landing falla antes del primer scroll. Mira dónde |
| 7 | Error | Si tu título necesita explicación, ya perdiste el vistazo |
| 8 | Contraste | Cinco botones confunden. Uno decide |
| 9 | Secreto | El popup que pusiste para vender tapa lo que vendes |
| 10 | Bucle abierto / pregunta | ¿Se entiende qué vendes antes del primer scroll? |

**Top 3**
1. **#1** — número + lista cerrada: el espectador sabe cuánto dura y qué recibe; se lee en < 2 s sin sonido.
2. **#6** — bucle abierto fuerte, pero depende de ver la maqueta ya en el frame 0.
3. **#10** — interpela directo; pierde la promesa de lista.

**Elegido: #1.** Reescrito en `script-proof` para no afirmar causalidad no medida ("pierde clientes") → "que tu cliente ve".
