# Impeccable Video Craft Floor (Anti-Slop)

Estándar único de calidad visual, tipográfica, cromática, espacial y de movimiento derivado de la skill **`impeccable`** (v4.13.16), adaptado a video, *motion graphics*, HUDs, overlays, HyperFrames, FigCraft y EffectCraft.

**Regla de precedencia:** **el brief y las `references/` reales del proyecto siempre ganan** sobre cualquier advertencia de patrón saturado (p. ej., pixel-art y sombras duras en Minecraft si están ancladas en `references/`). **Excepción:** los **bloqueos absolutos (*bans*)** nunca se saltan.

---

## 1. Principios rectores
- **Terminar el trabajo:** sin atajos ni plantillas genéricas; todo entregable sale completo (salvo assets que deba proveer el usuario).
- **Refinar preserva; rediseñar reemplaza:** no mezcles parches sobre una estética descartada. Pregunta antes de cambiar hechos, datos o copy verificable.
- **Evidencia real sobre suposiciones:** un escaneo o código limpio es solo el piso, no prueba de calidad. Verifica siempre el **render/frame/MP4 real** exportado.

## 2. Bloqueos absolutos (Bans)
- **Prohibido *kicker* o *eyebrow* sobre un titular:** borra la mini-etiqueta de adorno arriba del título (ningún brief la justifica).
- **Prohibidos símbolos cargados como adorno:** emblemas militaristas, supremacistas o de odio. (La documentación factual se conserva tal cual.)
- **Prohibido aprobar a ciegas:** nunca dar un gráfico o video por bueno mirando solo código o timeline sin inspeccionar frames/MP4 real.

## 3. Anti-Slop de estructura y superficie (*Refuse*)
Rechaza por defecto; solo se permiten si el brief o `references/` los exigen explícitamente:
- **Grillas de tarjetas idénticas** (`ícono + título + texto`) y **tarjetas anidadas dentro de tarjetas** (siempre incorrecto).
- **Plantilla *hero-metric* genérica:** número gigante + etiqueta pequeña + stats de relleno + acento.
- **Números de sección (`01 / 02 / 03`)** cuando la secuencia no aporta información real.
- **Texto en gradiente** (usa peso o escala para jerarquizar).
- ***Glass* / `blur` decorativo** sin función óptica específica.
- **Barra de color lateral** en un lado de una caja redondeada (borde izquierdo/derecho grueso, sombra *inset* o pseudo-elemento). Usa borde completo, tinte sutil o ícono/etiqueta.
- **Sombras duras con offset (`4px 4px 0`)** fuera de un mundo genuinamente neobrutalista o pixel/Minecraft anclado en `references/`.
- **Halos/glows de color con offset 0:** son decoración barata. Toda sombra real lleva *offset* y *blur* suave.
- ***Sparklines*, anillos de progreso y cajas redondeadas con sombra suave** usados en lugar de contenido o prueba real.
- **Monospace como disfraz técnico:** úsalo solo para código, datos o mediciones reales.
- **Fuentes de sistema genéricas (`Impact`, `Arial Black`, `Inter`, `Geist`)** como voz *display* sin justificación de `references/`: auto-aloja/carga una tipografía con carácter y verifica licencias y glifos.
- **Emojis o glifos Unicode** como íconos: usa librería real o SVG propio con trazo y grosor consistentes.
- **Máscaras geométricas** (`circle`, `polygon`, recorte radial) imitando el contorno orgánico de una foto: usa *alpha matte* o recorte real.
- **Imágenes IA genéricas de relleno** en videos narrados, educativos o de comunidades sensibles (p. ej. Minecraft o marcas reales): restan confianza y delatan *slop*; usa renders propios (Blender/EffectCraft), capturas reales o assets licenciados. *(Solo se admite imagen generada si el usuario la pide explícitamente, p. ej. para explorar una lámina antes de producir.)*
- **Claroscuro por "categoría"** (p. ej. oscuro solo por ser "tech"): elígelo según la escena real y la intención del video.

## 4. Tipografía (`typeset`)
- **Mínimas familias y roles:** respeta las **2 fuentes fijas** del canal y usa tamaños/pesos con saltos claros (reconocibles sin leer el copy).
- **Legibilidad y medida:** en bloques de texto, 45–75 ch (en pantalla de video, frases cortas); *tracking floor* `-0.04em`; `text-wrap: balance` en títulos cortos y `pretty` en cuerpo.
- **Texto claro sobre fondo oscuro:** compensa en los 3 ejes — un poco más de *line-height*, un toque más de *tracking* y un paso más de peso si hace falta.
- **Cifras tabulares (`tabular-nums`)** para contadores, precios, métricas y temporizadores.
- **Alineación óptica**, no solo matemática (en badges, botones y títulos cortos, verifica cómo cae visualmente la altura *x*).
- **Idioma y *fallbacks*:** comprueba tildes, `ñ`, `¿¡`, mayúsculas acentuadas y que ninguna letra caiga a una fuente distinta ni provoque saltos.

## 5. Color y contraste (`colorize`)
- **Roles, no bolsa de colores:** define fondo, superficie, texto primario/secundario, acento y estados semánticos (respeta máx. **3 colores fijos** de marca por canal).
- **Contraste mínimo WCAG:** texto normal **≥ 4.5:1**, texto grande y gráficos/íconos clave **≥ 3:1**.
- **Superficies de color:** tiñe el texto secundario desde el tono de la superficie o el primer plano; **nunca gris lavado**.
- **No depender solo del color:** acompaña estados y datos con texto, forma, ícono o posición.
- **Modo oscuro diseñado, no invertido:** define elevación y contraste explícitamente.
- **OKLCH para paletas nuevas:** varía luminosidad y reduce croma en extremos claros/oscuros. Evita cadenas de capas translúcidas que vuelvan impredecible el contraste.

## 6. Layout, ritmo y carga cognitiva (`layout` + `distill`)
- **Squint test:** al entrecerrar los ojos deben distinguirse en orden: (1) elemento primario, (2) secundario, (3) grupos mayores.
- **Proximidad antes que contenedores:** agrupa por cercanía y espacio antes de dibujar cajas o bordes.
- **Ritmo espacial:** escala base de 4 (grupos apretados, separaciones generosas, más espacio **arriba** de un título que abajo, simetría $X = X$ cuando aplique).
- **Memoria de trabajo ≤ 4 elementos** simultáneos en pantalla por golpe visual (sin muros de opciones ni ruido de igual peso).
- **Destilar sin empobrecer:** elimina bordes, sombras, etiquetas repetidas y decoración que no ayuden a entender. Una idea protagonista por escena; *copy* corto en voz activa y sin jerga innecesaria.

## 7. Motion y física (`animate`)
- **Una tesis de movimiento y 1 protagonista por golpe:** un **único momento focal** bien coreografiado > decenas de *fades* iguales dispersos. Evita mover cámara, tarjetas, toasts y texto compitiendo en el mismo segundo.
- **Reglas antes que efectos:** si un render se ve plano o genérico, corrígelo quitando ruido y ajustando jerarquía, encuadre y timing — nunca apilando glows, recortes ni grano excesivo encima para «rescatarlo» (una textura sutil anclada en `references/`, como `.am-grain`, sí es válida).
- **Propósito obligatorio:** cada animación explica estado, relación, continuidad o foco. Decorar por decorar es deuda de animación.
- **Material según significado:** no abuses solo de `transform`/`opacity`; usa `clip-path`, `mask`, `blur` acotado, luz o sombra cuando aporten claridad.
- **Duraciones de referencia:** `100–150 ms` micro-feedback · `150–300 ms` cambio rápido · `300–500 ms` transición/overlay · `500–800 ms` entrada focal.
- **Salida más rápida que entrada** y deceleración natural (`cubic-bezier(0.16, 1, 0.3, 1)` / *ease-out* exponencial). Nada de *bounce* o elástico por reflejo.
- **Stagger solo en listas reales** (con delay total acotado).

## 8. Triaje de pulido (`polish`)
Corrige en este orden exacto, sin perfeccionar una esquina dejando el resto flojo:
1. **Defectos bloqueantes / técnicos:** texto cortado, solapes accidentales, errores de render, datos engañosos o ilegibles.
2. **Jerarquía, layout y deriva de sistema:** tokens inconsistentes, *one-offs* que deberían ser componente compartido, encuadre roto.
3. **Inconsistencias visuales y de motion:** curvas/duraciones dispares, contraste dudoso, texturas desconectadas del movimiento, íconos de distinta familia.
4. **Limpieza:** estilos muertos, código duplicado, assets huérfanos y relleno visual sobrante.

---

## 9. Listón Awwwards / Jury (solo lo que se traslada a video)
Reglas seleccionadas de `awwwards` y `jury` — sin ruido exclusivo de web (SEO, *hover*, DOM, *axe*).

### Dirección y oficio (`awwwards`)
- **Punto de vista propio (test de genericidad/portabilidad):** pregunta siempre *"¿un modelo genérico habría hecho esto?"* y *"¿esto podría pegarse igual en otro canal?"*. Si la respuesta es sí, falta identidad propia del tema.
- **Cada frame estático es un póster:** pausa en cualquier cuadro clave — tipografía, espacio e imagen deben sostenerse solos. **El movimiento amplifica una composición; nunca rescata una mala.**
- **Un *motion verb* y un solo momento firma:** define en una frase cómo se mueve la pieza (p. ej. *"desliza como película"*, *"asienta como papel"*, *"cierra como obturador"*). Un momento firma impecable vale más que diez efectos sueltos. Quieto no es muerto: deja una respiración sutil en reposo.
- **Orientación en < 3 s y teatro proporcional:** el espectador entiende dónde está y por qué importa en menos de 3 s. Misma vara de calidad siempre; solo escala el espectáculo al brief.
- **Diseño vertical nativo:** un 9:16 se **recompone** para pantalla vertical, nunca es un 16:9 aplastado.
- **Honestidad de contenido:** sin métricas, logos, premios ni resultados inventados. Todo supuesto se marca explícitamente.

### Auditoría ciega y basada en evidencia (`jury`)
- **Evaluar a ciegas:** quien editó puntúa la *intención*, no el resultado. En QA (`video-jury`), juzga **solo** el `.mp4`, `contact-sheet.jpg` y `report.json` (sin notas ni guion como excusa; idealmente en una pasada fresca).
- **Sin evidencia no hay puntos:** cada fallo o logro cita un timestamp/cuadro exacto y propone el ajuste concreto (p. ej. `"00:14: el título salta a 4 líneas; bajar escala"`, nunca `"mejorar tipografía"`).
- **Reconocible desde un recorte:** un acabado sobresaliente conserva su lenguaje visual incluso aislando un solo cuadro.

---

## 10. Estándar de acabado v3 — Extrapolado de producción real (todos los nichos)
Lecciones transversales validadas en `minecraft-video-suite` y `agency-video-suite` (2026-12-19 a 2026-12-23):
- **Referencias medidas, nunca solo prosa:** antes de fijar estilo en un nicho nuevo, mide ≥ 3 referentes cuadro a cuadro (FPS, cortes/min, LUFS, curvas, tiempos) y elimina cualquier adorno inventado que no aporte al referente ni al brief.
- **Benchmarks sobre escena real:** cada suite mantiene 1–3 vistas aprobadas (`preview`) compuestas sobre fondo/escena real. Prohibido entregar escenas de solo rectángulos planos sobre fondo liso; usa luz direccional, grano/textura sutil, sombra de contacto real o eleva la capa *hero* a un motor 3D/compositing real (Blender/EffectCraft) cuando el volumen lo exija.
- **Cadencia expresiva y *overlap*:** cámara, mundo y transiciones corren fluidos al FPS completo (**`60 fps`** en UI motion puro; `24`/`30` en 3D cinematográfico o *live-action*). En overlays y transiciones, permite solape cruzando el corte para dar energía *snappy*.
- **Interacción táctil y capas claras:** punteros o toques usan trayectoria curva, presión y respuesta visible (nunca un disco plano estático). Separa texto integrado en la escena (obedece perspectiva/luz/desenfoque) de rótulos planos para leer (siempre nítidos encima).
- **Cero congelados y cero estancamiento > 3 s:** todo *hold* > 0,8 s mantiene deriva de cámara, progreso vivo o micro-respiración (salvo pausa dramática explícita), y ningún plano sostiene > 3 s el mismo sujeto/fondo cambiando solo una etiqueta diminuta ilegible en móvil.
