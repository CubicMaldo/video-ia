---
name: script-brief
description: Paso S del método SCRIPT. Rellena el brief del episodio (nicho, audiencia, trabajo del video, plataforma, duración, objetivo, tono, tema, repetibilidad, CTA) y calcula el conteo de palabras objetivo. Universal para todos los canales.
---

# S — Set the brief

Un pedido vago produce un guion genérico. Completa `episodes/<ep>/brief.md` antes de escribir una sola línea de voz.

## Las 3 preguntas previas (selector de estilo)

1. **¿Quién está mirando?** Scrollers rápidos buscan energía; compradores B2B / founders buscan calma, claridad y confianza. Ajusta el ritmo a su estado mental.
2. **¿Cuál es el trabajo del video?** *Entretener* (velocidad/tensión) · *Enseñar* (claridad) · *Inspirar* (emoción) · *Vender* (confianza y prueba real).
3. **¿Qué puedes producir cada semana sin quemarte?** *Cámara*, *demos de pantalla*, *3D (Blender)* o *gráficos faceless*.

## Campos obligatorios

Nicho / canal · Audiencia (qué sabe y qué le importa) · Trabajo del video · Plataforma (Shorts / TikTok / Reels / YouTube largo) · Duración y palabras · Objetivo (seguidores / comentarios / guardados / suscripciones / leads o demos) · Tono · Tema (una sola idea) · Debe incluir (datos, pruebas, historias, demos, ejemplos) · CTA (una línea).

Si falta alguno y no se deduce del proyecto, pregunta (máx. 3 preguntas cortas). No inventes datos del canal ni del cliente.

## Reglas de ideación, packaging y consistencia (antes del guion)

- **Test del espectador (1 oración) y deseo:** nadie abre el feed esperando tu último video; buscan *entretenimiento*, *información*, *curiosidad* o *solución*. Escribe la idea en **una sola oración** y compruébala sin explicación extra: ¿se entiende al instante y genera una pregunta en la cabeza? *(Ej.: «Jugando Minecraft con mods nuevos» falla; «Hice a cada mob 100× más fuerte» abre curiosidad inmediata.)* Si no pasa el test, vuelve al tablero **antes** de escribir o animar — la edición nunca salva una idea floja.
- **Stakes y progresión:** declara qué está en juego, qué cambia o escala del inicio al final y qué razón concreta tiene el espectador para no salirse a mitad.
- **Packaging antes del guion (curiosidad + *vibe match*):** aprueba **título candidato** y **concepto visual de miniatura** (video largo: 3 conceptos distintos en texto/boceto) o **frame `0–1 s` sin sonido** (Short) junto al brief, no al final en la etapa 11. El *packaging* debe **coincidir en tono y energía** con el video real (*chill/cozy*, caos, humor seco, horror): un título/miniatura de hype para un video tranquilo genera abandono inmediato.
- **Formato probado con giro (*Caballo de Troya*), síntesis combinatoria y anti-clon literal:** en canales en crecimiento, los títulos descriptivos (*«Construyendo mi granja parte 4»*, *«Mi mundo nuevo»*) solo funcionan si la audiencia ya te conoce. Apoya la idea en un **formato reconocible + 1 giro propio** o **cruza 3–4 piezas probadas de nichos distintos** (*universo/sujeto conocido + escenario hipotético/conflicto + rol del espectador «tú» + formato visual repetible*). **Nunca clones literalmente el empaque** de un viral pequeño recién salido sin elevar el conflicto visual.
- **Validación en 3 filtros (nicho o formato nuevo):** no valides una apuesta por 1 solo outlier. Comprueba (1) **demanda multi-creador** (la misma premisa funciona en ≥ 3 canales independientes, incluso en otros idiomas), (2) **breakouts recientes** (canales pequeños despegando en los últimos 30 días: secciones «recientes» y «canales pequeños» de `trends/`; mejor si «rupturas de formato» marca `SI`, porque otros 3 videos del canal repitieron el resultado) y (3) **baja concentración Top-5** (`top5_share` en `trend-scout.py`: si 3–5 canales acaparan casi todas las vistas, el espacio está cerrado). Busca una **razón repetible para ver el canal**, nunca repetir el mismo video cambiando detalles mínimos.
- **3 hipótesis pre-publicación (en `brief.md`):** antes de producir/publicar, escribe en una línea **(1) para quién es**, **(2) por qué hará clic / se quedará en frame 0** y **(3) qué lo mantendrá mirando**, para auditar luego en `script-track` cuál se cumplió y entrenar reconocimiento de patrones.
- **1 único experimento por episodio:** copia la única debilidad elegida en `next_experiment` del episodio anterior (`retention-tracker.csv`). No cambies 5 palancas a la vez o no sabrás qué movió la aguja.
- **Anti-ideas obvias de IA:** partir de outliers reales (propios o de nichos adyacentes con `_shared/tools/trend-scout.py`) y descartar las primeras 10 ideas genéricas que proponga el modelo. Si el creador aporta 45 s de nota de voz o 4–5 líneas crudas con su humor/giros, usarlas como base literal antes de redactar.
- **Prueba de ampliación (anti-10K):** validar que alguien fuera del núcleo *hardcore* entienda por qué le importa (misterio, problema humano, nostalgia o contraste universal) antes de dominar el lore técnico del nicho.
- **Formato entendible en ≤ 1 s** y repetible (nueva idea/giro dentro de la misma premisa reconocible).
- **No juzgar antes de 10 Shorts** (los primeros 10 suelen rendir debajo de la mediana del canal); mantener **1 estilo × 10 videos** antes de cambiar estética, y si en **20–30 Shorts** no hay un hit real (≥ 3× mediana), cambiar la idea/formato.
- **Máx. 2 fuentes fijas** y **máx. 3 colores fijos** (fondo, texto, 1 acento).
- **Misma lógica de primer frame** reconocible en ≤ 1 s sin sonido.

## Palabras por duración (≈2.3–2.5 palabras/s)

| Duración | Palabras | Uso |
| :-- | :-- | :-- |
| 15 s | 35–40 | un dato, teaser |
| 30 s | 70–75 | tip rápido / anuncio sobrio |
| 60 s | 135–150 | historia, breakdown, auditoría rápida |
| 5 min | 700–750 | explicador / caso de estudio |
| 10 min | 1 400–1 500 | deep dive |

Un Short de 40 s ≈ 90–100 palabras. *En Shorts, la tabla sirve solo para estimar: el video dura lo que pida la historia y ni un segundo más.*

## Salida

`brief.md` completo (con Test de 1 oración, *stakes*/progresión, packaging pre-guion y único experimento) + línea `Palabras objetivo: N (±10 %)`. Siguiente: `script-hooks`.
