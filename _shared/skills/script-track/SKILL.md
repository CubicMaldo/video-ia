---
name: script-track
description: Paso T del método SCRIPT. Analiza hooks y métricas de los últimos videos (vistas 3 s, retención media, caídas, compartidos, comentarios, conversiones/CTA) y devuelve 3 reglas para el siguiente brief, manteniendo hooks-swipe.md y retention-tracker.csv.
---

# T — Test & track

## Diagnóstico

| Métrica | Dice | Acción |
| :-- | :-- | :-- |
| Vistas vs. mediana (últimos 20) | baseline real del canal (hit = ≥ 3× mediana) | si hay hit, repetir formato 5 veces; si van 20–30 sin hit, cambiar idea |
| Visto vs. deslizado (*Viewed vs. Swiped Away*, Shorts) | si el frame 0–1 s y la idea pasan el muro de ~1K | abrir con el momento más raro en silencio; descartar intros lentas |
| Vistas en los primeros 3 s / retención 30 s | si el hook retiene tras el arranque | probar otro estilo de hook |
| CTR (título + miniatura, video largo) | si la promesa genera clic | cambiar ángulo o contraste visual |
| Tiempo visto absoluto (`avd_sec`) y `%` (`avd_pct`) | cuánto tiempo real retiene (90 % de 15 s = 13,5 s engaña) | evaluar ambos juntos; si cae a mitad, meter giros/historia |
| Zona de caída (`main_drop_timestamp`) | **0–3 s** = fuga de apertura · **mitad** = tramo aburrido · **últimos s** = final telegrafiado o 1–2 s de sobra tras el remate | cirugía exacta en esa zona (cortar cola, acelerar medio o rehacer frame 0) |
| Compartidos / guardados | si vale la pena pasarlo | payoffs o pruebas más útiles/sorprendentes |
| Espectadores nuevos → ocasionales / habituales (*Audiencia* en Studio) | si la gente vuelve entre episodios | mantener personajes, universo y barra de calidad tras cada hit |
| **Progreso de *craft* (`craft_check`)** | en los primeros 10–20 videos, las vistas oscilan por ruido; mide mejora de habilidad (`idea / packaging / intro / medio`: `mejor / igual / peor`) | confirmar que al menos 1 habilidad clave subió frente al episodio anterior antes de juzgar solo por subs o vistas |
| Comentarios | si el tema o CTA aterriza | pregunta más simple y concreta |
| Clics / leads / demos *(canales comerciales)* | si genera confianza real | reforzar prueba visual y simplificar CTA |

## Diagnóstico por techo de vistas (Shorts)

Cada techo pide un arreglo distinto; aplicar el remedio del techo equivocado rompe lo que sí funcionaba:

| Techo | Qué significa | Qué hacer |
| :-- | :-- | :-- |
| **0–3 vistas en 48 h** | Higiene de cuenta o filtro anti-spam (no es solo el video) | Confirmar los 3 niveles en **Acceso a funciones** (estándar, intermedias y **avanzadas** / *Feature Eligibility*) en YouTube Studio; espaciar subidas (nunca volcar lotes en 1 h) |
| **0–100 vistas repetidas** | Señal de contenido IA masivo o reutilizado | Meter identidad propia (Blender/cámara real, guion desde *brain dump* propio, voz propia) |
| **300–1K vistas** | Presentación estática, arranque flojo o canal sin premisa clara | Cambiar *cómo* se presenta (frame 0–1 s en silencio, movimiento) o *de qué* va el canal; no subir más de lo mismo |
| **3K–10K vistas** | La audiencia semilla responde, pero no escala fuera del nicho *hardcore* | **No cambiar de nicho.** Reencuadrar hook/historia con puente universal (misterio, nostalgia, problema humano) |
| **20K–40K vistas** | Idea y formato funcionan; hay una fuga exacta en retención | **No rehacer el formato.** Cirugía segundo a segundo en la gráfica (sobre todo cortar 1–2 s de sobra tras el remate) |

## Procedimiento

1. Pide al usuario (no inventes cifras) los últimos N videos: hook, vistas, *Viewed vs. Swiped Away* (Shorts) o CTR (largo), retención 30 s, tiempo promedio visto en segundos (`avd_sec`) y porcentaje (`avd_pct`), compartidos, punto de caída y (si es canal comercial) clics/leads.
2. Actualiza `episodes/retention-tracker.csv` (plantilla en `_shared/templates/retention-tracker.csv`), calculando la **mediana de vistas interesadas de los últimos 20 Shorts** (`median_20_views`) y el ratio `engaged_views / mediana` (`hit_ratio`).
3. Marca como **hits** los episodios con `hit_ratio ≥ 3` (aunque sean pocos miles de vistas) y compáralos lado a lado: formato, primer segundo sin sonido y tipo de idea.
4. Aplica las reglas de iteración:
   - **1 debilidad por subida:** elige **un único cuello de botella** del episodio recién medido (ej. intro `0–8 s`, portada, caída a mitad → falta progresión), escríbelo en `next_experiment` y **cópialo al campo «Único experimento» del siguiente `brief.md`**. No cambies 5 cosas a la vez.
   - **Evalúa *craft* (`craft_check`) e hipótesis:** anota en `craft_check` qué habilidad mejoró, siguió igual o empeoró frente al video anterior (`idea`, `packaging`, `intro`, `medio`), y contrasta las **3 hipótesis pre-publicación** de `brief.md` (*quién · clic/frame 0 · retención*) marcando explícitamente qué supuesto se cumplió y cuál falló.
   - **Rachas:** tras un hit (≥ 3×–5× mediana), haz los **siguientes 5 Shorts** con ese mismo formato y un giro nuevo (sin aflojar la calidad ni saltar a otro concepto).
   - **Ventana de pivote:** no juzgues un formato en los primeros **10 Shorts** (suelen rendir debajo de la mediana; respeta **1 estilo × 10 videos**). Si a los **20–30 Shorts** no hay un hit real, **cambia la idea/formato** (no el horario ni la frecuencia).
5. Escribe **3 reglas** nuevas y añádelas a `references/` o al `brief.md` del siguiente episodio.
6. Guarda los hooks ganadores en `references/hooks-swipe.md` (una línea: hook · estilo · métrica). Con ~10 videos úsalos como ejemplos en `script-hooks`.
