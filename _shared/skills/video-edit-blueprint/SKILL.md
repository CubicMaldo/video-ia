---
name: video-edit-blueprint
description: Diseña el esquema de edición (edit-plan.md) de un video o episodio antes de cortar o animar. Detecta nicho, audiencia, eje autenticidad↔entretenimiento y analiza las referencias reales del proyecto (references/, AGENTS.md, skills locales), aplicando el marco de 4 pilares de retención y narrativa primero. Escalable a cualquier nicho futuro.
---

# Blueprint de Edición (Nicho + Referencias + 4 Pilares)

Editar no es solo quitar silencios, trabas ni tomas malas: cada decisión construye la experiencia que vino a buscar la audiencia. **Historia primero, herramientas después.** Corta cualquier plano que no haga avanzar la historia, aunque se vea increíble.

Esta skill corre **antes** de `video-pacing-edit` / `video-motion-graphics` (y complementa a `script-structure` y `script-retention`) para entregar un **`edit-plan.md`** concreto, calibrado al proyecto actual.

## Paso 0 — Auditoría del proyecto (Referencias primero)

Antes de proponer ritmo, cortes, gráficos o música, inspecciona **en este orden** lo que ya existe en la carpeta del proyecto:

1. `AGENTS.md` / `docs/BRIEF.md` — reglas operativas, stack real y lecciones previas de otros episodios.
2. `.agents/skills/` — skills propios del nicho (p. ej. `mc-style-speedsilver`, `agency-style-sales`, o los de un canal nuevo).
3. `references/` — capturas reales, análisis de estilo, tablas de cadencia medida, patrones de animación, paleta y tipografía.
4. `episodes/<ep>/brief.md` y `script.md` (si existen) — promesa, trabajo del video, duración objetivo, plataforma y beats.
5. `assets/sfx/`, `assets/music/` y `_shared/assets/INDEX.csv` — categorías reales disponibles para no inventar audio inexistente.

**Extracción de gramática desde `references/` (3 ejes):** si el proyecto ya tiene videos o tableros de referencia (subcarpetas por tipo de plano, hojas de keyframes), no te quedes en "imitar la vibra"; analiza y documenta tres cosas:
1. **Colocación en el guion:** qué tipo de escena entra según la función de la frase (regla útil: *al anunciar un concepto/punto nuevo, sostén A-roll o plano ancla; al describirlo o dar ejemplo, muéstralo con B-roll/gráfico/animación*).
2. **Composición:** paleta, par tipográfico, jerarquía, bordes, texturas y punto focal.
3. **Lógica de animación:** duración, *easing*, paneo/seguimiento de cámara y si las texturas se mueven **con** el elemento (nunca congeladas encima).

**Gate Anti-Slop (cero suposiciones + Impeccable):**
- Aplica siempre el piso visual en `video-ia\_shared\IMPECCABLE-VIDEO-FLOOR.md` (`..\_shared\IMPECCABLE-VIDEO-FLOOR.md` desde cualquier suite: bans, tipografía, contraste WCAG, layout/memoria ≤ 4 elementos y física de motion). El brief y `references/` ganan sobre defaults de categoría, excepto en los *bans*.
- Si `references/` está vacío o no define estilo/cadencia para un canal nuevo, **detente y pide 2–3 referencias reales** (videos, timestamps o capturas) + respuesta a: *¿quién mira?, ¿para qué viene (entretener / enseñar / inspirar / vender)?, ¿qué nivel de autenticidad vs. estimulación espera?*
- Si el proyecto ya tiene referencias pero aún no tiene perfil en [niche-profiles.md](niche-profiles.md), extrae sus parámetros medidos y sugiere añadir un perfil nuevo ahí para reutilizarlo.

## Paso 1 — Perfil de nicho y eje Autenticidad ↔ Entretenimiento

Consulta [niche-profiles.md](niche-profiles.md) y posiciona el video en estos 6 ejes **antes** de decidir tiempos de corte:

1. **Audiencia y expectativa:** romper la experiencia que el espectador espera provoca abandono inmediato.
2. **Motivo o concepto visual unificador:** elige un marco que encaje con el tema (p. ej. *diario/postal, catálogo, dossier, tablero técnico, revista, cinemática 3D*) en lugar de pegar clips sin hilo. Las referencias en `references/` pueden venir también de cine, animación, videojuegos, libros o diseño editorial.
3. **Dial Autenticidad ↔ Entretenimiento (Pilar 1):**
   - *Autenticidad / compañía* (tipo hangout o conversación): tolera pausas naturales, cortes espaciados y ritmo respirado; recortar todo el aire mata la cercanía.
   - *Entretenimiento / alta estimulación*: poda agresiva de pausas, tensión continua y estímulo visual constante.
   - *Intermedio (educación / B2B / documental / ensayo)*: poda lo muerto, pero **deja respirar** datos, demos y pruebas para que el espectador alcance a leer y sentir confianza.
4. **Objetivo emocional (inicio → medio → fin):** fija qué emoción debe sostener cada bloque y qué cambio debe sentir el espectador al cerrar.
5. **¿Voz primero o música primero?** En explicativos, B2B y *story* con guion, **la voz manda**. En vlogs visuales, viajes o piezas muy atmosféricas sin guion rígido, **la música puede elegirse primero** para dar forma y BPM al arco antes de secuenciar los clips.
6. **Herramienta subordinada a la historia:** usa el stack del proyecto (HyperFrames, FilmCraft, FigCraft/EffectCraft, Blender, DaVinci, Premiere, etc.) según el plan, no al revés.

## Paso 2 — Esquema sobre los 4 pilares

### Pilar 1 — Ritmo y poda con intención (no por reloj)
- No existe una duración universal de plano. Define rangos orientativos por fase (**hook / desarrollo / clímax o prueba / cierre**) basados en `references/`.
- Alterna **planos largos que respiran** con **secuencias rápidas/picadas**: acelera en acción o listas densas; frena y deja pausa en frases clave, revelaciones emocionales o pruebas que requieren lectura.
- **Corte al pico de audio:** cuando cortes al ritmo de la música, coloca el cambio visual **ligeramente *antes* del pico** (la luz llega antes que el sonido), nunca tarde.

### Pilar 2 — Variedad visual sana (sin papilla visual)
**Regla de un trabajo (*One Job Rule*):** cada visual/B-roll/gráfico debe justificar un rol exacto (`Prove it` → siempre prueba/captura real licenciada; `Set the feeling`; `Show the contrast`; o `Just me` sin gráfico en líneas puente y cierre) y aterrizar en la **palabra exacta** que lo nombra. En *callbacks* se reusa el mismo visual; si el *payoff* depende del color real, no se sobreescribe con un filtro global. Si no hay trabajo claro, no se agrega gráfico.

Asigna un rol explícito a cada capa visual:
- **A-roll** (sujeto visto y oído, o plano ancla principal en *faceless*): personal, alta autoridad. Resérvalo para momentos cortos, seguros y de mayor peso.
- **B-roll / demos / gameplay / 3D:** ilustra lo dicho y comunica más rápido y claro que una cabeza parlante; úsalo como columna vertebral visual. En episodios montados en FilmCraft, ancla cada clip a la frase exacta de `voice.words.json` en `edit/broll.json` (con `license` y `source` explícitos; prioriza material propio/licenciado) usando `_shared/tools/broll.py`.
- **Stock footage:** solo como apoyo puntual; en exceso se siente perezoso.
- **Motion graphics:** reservados para explicar lo complejo o lo aburrido-pero-esencial de forma rápida y legible.
- **Contexto inmediato para no iniciados:** nunca asumas que el espectador conoce el evento, el torneo o la jerga del nicho; aclara rápido qué ocurre y por qué importa. Recorta tomas repetitivas, descarta clips con **títulos quemados** heredados del crudo, usa **pantalla dividida** cuando agilice comparaciones o simultaneidad, y **limpia logotipos o ruido visual** que distraigan.
- **Capas por recorte (*cutout*) y *prop check*:** en momentos de alto impacto, separar sujeto del fondo permite **texto detrás del sujeto** o fondo desaturado/B&N con sujeto en color. **Regla obligatoria:** los recortes automáticos suelen omitir objetos clave que el sujeto sostiene (barra/pesas, producto, herramienta); revísalo y **restaura el *prop*** frame a frame antes de renderizar.
- **Evita la "papilla visual":** no cortes solo para acortar el plano. Si un clip sigue siendo interesante durante 10 s, déjalo en pantalla.
- **Reacciones y montaje de voces:** aprovecha tomas de reacción (público, clientes, compañeros) para multiplicar la carga emocional, y une frases complementarias de distintas personas cuando acelere la historia con naturalidad.
- **Sabor sin meter cortes extra:**
  - Deriva lenta de escala, posición o perspectiva en planos/imágenes estáticas; *punch-in* brusco en A-roll para remarcar líneas clave.
  - **Captions y tipografía jerárquica con propósito** (no relleno de espacio muerto): enfatiza las palabras clave (**≤ 3 palabras** simultáneas en ritmo rápido; hasta ~5 en composiciones editoriales minimalistas) combinando las **2 fuentes del proyecto** — palabra central con más peso/escala y palabras secundarias más pequeñas encajadas arriba o abajo.
  - **Guía de foco en gráficos/capturas/arte** (nunca soltar una imagen llena sin guiar el ojo): anima el punto de interés, oscurece o desenfoca bordes, añade textura sutil coherente si el estilo lo pide, usa tinte semántico (rojo = riesgo/negativo, amarillo/verde = positivo/prueba) y marcas limpias (círculos, flechas, subrayados). Evita glows neón baratos o gradientes violetas salvo que las `references/` reales exijan un bloom sutil y controlado.

### Pilar 3 — Continuidad visual, jerarquía y microdetalles
- Flujo visual continuo con mínima fricción; **rompe la continuidad solo a propósito** para sacudir la atención en giros clave.
- **Secuenciación por revelación y contraste:** agrupa tomas con lógica (ej. *planos detalle* que siembran atmósfera → *elemento puente* → *plano abierto/reveal* cuando entra la voz o el beat) y busca contraste entre cortes consecutivos (**grande vs. pequeño, cálido vs. frío, oscuro vs. claro**).
- **Entradas de gráficos:** todo gráfico entra animado al cuadro **o** entra de golpe acompañado de un SFX que lo justifique (pop, shutter, click, tick). Nunca aparecer "mudo y flotando".
- **Eye-trace entre cortes:** el foco del plano entrante debe quedar cerca de donde miraba el espectador al salir del anterior; evita saltos bruscos de izquierda a derecha sin motivo.
- **Transiciones:** sutiles y a pantalla completa solo cuando ayuden a un cambio real de bloque o tiempo.
- **Cohesión de color/cámaras, *loop* y cero descuadres:** iguala color/textura (ej. fondo frío/teal protegiendo el **tono cálido de la piel** y sin sangrado obvio en máscaras) si mezclas clips de cámaras distintas. En *shorts*/montajes de impacto, **cerrar con el mismo plano o motivo con el que abrió** genera *loop* limpio y empuja replays. Un solo *flash-frame* donde asoma otro plano rompe la inmersión: revisa bordes de corte y solapes antes de exportar.
- **Composición, espacio negativo y legibilidad:** tamaño, posición, contraste, *tracking*/*line-height* cuidados y espacio uniforme ($X = X$) respetando la marca (**máx. 2 fuentes, máx. 3 colores fijos**; verifica tildes/diacríticos del idioma y evita clichés quemados como "amarillo cinematográfico" por defecto).

### Pilar 4 — Audio inmersivo (segunda vía sensorial)
El diálogo siempre manda (voz clara y por encima). Diseña tres pistas con intención:
- **Colas y suavizado de ambiente/público:** nunca cortes el sonido de multitud o ambiente en seco salvo que sea un efecto cómico/dramático intencional. Usa **colas de reverberación**, **reverberación invertida** y **delay/eco** para que la energía se apague con naturalidad y genere tensión antes del siguiente plano. También puedes **estirar el ambiente de un clip clave** (mar, sala, ciudad) bajo varios cortes seguidos para unificar la escena.
- **Capas de sonido con propósito (no efectos sueltos):** para momentos de escala o evento importante, combina texturas complementarias (ej. *clicks/flashes* + *whoosh* + *sub-impact*) y atenúa frecuencias vocales duras/estridentes (EQ) para que la mezcla suene grande y limpia sin tapar la voz.
- **SFX contextuales y táctiles:** *whooshes* en movimiento, *ui/clicks/pops* en callouts y micro-efectos táctiles (*foley*) en interacciones (ver `_shared/assets/sfx/` y `sfx-find.mjs` / `motion/cues.json`). Prohibidos lechos en bucle o el mismo efecto repetido en todo el video.
- **Cues emocionales y *drops* (con moderación):**
  - *Risers / flicker:* construyen anticipación y carga eléctrica antes de un *payoff* o flash/reveal grande.
  - *Bass pull:* retirar/succionar graves justo antes de un golpe principal para multiplicar la pegada.
  - *Shutter / click duro:* ancla cortes secos y cambios de plano agresivos.
  - *Hits / impacts:* liberan tensión y anclan beats clave.
  - *Drones:* crean misterio o suspense en tramos oscuros/tensos.
- **Análisis numérico de beats (si el agente no escucha):** extrae por código la sección de mayor energía y los timestamps de cada beat/golpe para alinear cortes y flashes con datos verificables, no a ojo.
- **Música sin monotonía ni silencios muertos:** mapea cada bloque a un mood real de `_shared/assets/music/` (`ambient`, `cinematic`, `corporate`, `documentary`, `epic`, `instrumental`, `lofi`, `story`, `tension`) con *ducking* bajo la voz. **Evita repetir enseguida la misma pista o dejar varios segundos de silencio total involuntario**: varía la pista, ajusta percusión/energía o sostén con textura sonora (*room tone*, colas, *drones*).
  - **Corte en seco:** solo intencional, para sacudir la atención o poner un foco sobre una frase clave.
  - **Fade out lento:** señala final de segmento y abre anticipación para el siguiente.
  - **Sync a cambio de tema:** alinea drops/golpes/dips musicales al salto *problema → solución* o entre capítulos.

## Paso 3 — Entregable: `edit-plan.md` (con revisión humana previa)

**No saltes directo a animar o renderizar con un plan automático sin revisar.** En video con material crudo, parte de transcripción palabra a palabra (recorte de silencios con *padding* natural: ~30 ms en ritmo ágil, más en *hangout*) y presenta `episodes/<ep>/edit-plan.md` (o en la ruta del proyecto si no usa `episodes/`) con **opciones recomendadas extraídas de `references/`** junto a cada tramo del guion para que el usuario apruebe o ajuste antes de producir:

```markdown
# Edit Plan — <Episodio / Proyecto>

## 1. Diagnóstico (basado en referencias reales)
- **Nicho y perfil base:** <nombre en niche-profiles.md o nuevo>
- **Audiencia y trabajo del video:** <quién mira + entretener/enseñar/inspirar/vender>
- **Eje Autenticidad ↔ Entretenimiento:** <1–10 + qué pausas se conservan/podan y padding ms>
- **Emoción arco y motivo visual:** <inicio → medio → cierre + concepto unificador: postal / dossier / HUD / catálogo / ...>
- **Referente motor:** <Voz primero | Música primero>
- **Referencias consultadas:** <rutas exactas en references/ + skills + AGENTS.md>
- **Tokens visuales heredados:** <2 fuentes (con soporte de tildes/ñ), 3 colores, zona segura, export: p. ej. 4K 30 fps YouTube / 1080p 30 fps Reels-TikTok>

## 2. Reglas de montaje del episodio
- **Cadencia orientativa:** Hook <X–Y s> · Desarrollo <X–Y s> · Clímax/Prueba <X–Y s> · Cierre <X–Y s>
- **Balance de metraje:** A-roll / ancla <% o uso> · B-roll / demo / 3D <%> · Motion graphics <%> · Stock <%>
- **Reglas de spice & foco:** <punch-ins, deriva en estáticos, captions/jerarquía, guía de foco, texturas ancladas al movimiento>
- **Continuidad & eye-trace:** <entradas animadas/SFX, transiciones permitidas, rupturas intencionales>
- **Audio:** Moods musicales por bloque (`assets/music/<cat>/`) sin repetir pista seguida · Estrategia de capas SFX + colas de ambiente/reverb/delay + táctiles (`assets/sfx/<cat>/`) · EQ voz · Dinámicas clave (corte en seco intencional / fade / sync)

## 3. Mapa de edición por bloque / beat
| Bloque (tiempo est.) | Guion / intención | Visual elegido (A/B/MG/split) + ref. | Contexto / foco / reacciones | Transición / entrada | Música (mood + variación) | Capas SFX / colas |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Hook (0:00–...) | ... | ... | ... | ... | ... | ... |

## 4. Manifiesto de assets (antes de construir)
- <Imágenes, B-roll, pinturas/capturas, fuentes y SFX necesarios — pedir al usuario lo que falte en vez de improvisar>

## 5. Criterios de corte, limpieza y microdetalles
- <Qué quitar sin piedad aunque se vea bien (tomas repetitivas, títulos quemados del crudo, ruido visual/logos, jerga sin contexto)>
- <Qué dejar respirar (reacciones clave, pruebas, frases de peso, tiempo de lectura de gráficos)>
- <Revisión final: 0 *flash-frames*/descuadres, 0 silencios muertos involuntarios, 0 cortes secos de público sin cola>

## 6. Retroalimentación post-publicación (completar tras video-jury / script-track)
- **Qué retuvo:** ...
- **Dónde cayó / qué fricción se vio:** ...
- **Ajuste para el próximo episodio:** ...
```

## Paso 4 — Ciclo Borrador → *Picture Lock* → Audio → Iteración

Ningún esquema ni primer render es definitivo (asume que el **primer borrador está al 60–70 %**):
   Antes de animar, el storyboard de la skill `storyboard` debe estar aprobado.
1. Con `edit-plan.md` aprobado y assets listos, construye gráficos (`video-motion-graphics` o `hyperframes`) y monta la secuencia (`video-pacing-edit`).
2. **Revisión visual antes del audio final (*picture lock*):** comprueba jerarquía de texto, cortes bruscos entre animaciones seguidas, texturas ancladas al movimiento, duración suficiente de lectura y detalles de encuadre/puntuación. Corrige primero lo visual.
3. Con la imagen cerrada, aplica la pasada final de **música y SFX** guiada por `references/` y el Pilar 4.
4. **Revisión doble contra referencia (timeline + export real):** audita el `.mp4` exportado con `video-jury` **comparándolo contra `references/`** (un render puede perder capas, fuentes, *props* en recortes o enlaces que sí se veían en el timeline). Corrige en rondas acotadas hasta clavar la vara de referencia.
5. Tras publicar o probar, rellena la sección 6 de `edit-plan.md` (y `script-track` si hay curva de retención). Si un hallazgo aplica a **todo** el canal, promuévelo a `AGENTS.md` o a `references/` del proyecto.

## Notas de diseño de la skill

Sintetiza los principios de edición y narrativa de *The Four-Pillar Editing Framework* (`sLgHqZSe2o0`), los fundamentos de *story-first / pacing / design / sound / iteration* (`954L0eVIdaE`), las técnicas de acabado en audio, contexto visual y microdetalles (`jA1lXwAwnEo`), el flujo *references → gramática en 3 ejes → plan revisable → manifiesto de assets → borrador/picture lock → sonido* (`g9xoKm5DEeU`), las reglas de motivo visual, secuenciación por contraste/revelación, corte antes del pico, ambiente extendido, espacio negativo y cohesión de color/export (`gGZWWIUvMxA`), y las técnicas de curación de crudo, *cutout* + *prop check*, análisis numérico de beats, *shutter/flicker/bass pull*, *loop* visual y autoevaluación contra referencia (`oEu-pVEZcX4`), omitiendo consejos de carrera profesional, hardware/suscripciones y promociones de cursos.
