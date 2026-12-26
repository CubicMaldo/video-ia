Episodio ep03-memoria-puerta, siguiendo el WORKFLOW (_shared/WORKFLOW.md y docs/WORKFLOW.md).

Concepto:
Adaptación en Minecraft 3D del Reel de @kuientor (https://www.instagram.com/reel/Devj_JRxo0K/ — 90.337 likes, 10,70 s, 720x1280, 29,97 fps). Es el gag del "efecto puerta": el texto en pantalla vive físicamente en 3D dentro de cada espacio. Al salir por el arco principal de la casa, la última línea se queda físicamente atrás (espejada y en perspectiva detrás del personaje, ocluida de forma natural por su cuerpo y el marco de madera).

Texto propuesto (ajustable al aprobar historia; sin el punto suelto que tenía el Reel original):
- Adentro de la casa (Cámara 1, completo):
  El tipo de memoria que tienes
  cuando sales de tu casa
  a farmear madera:
- Afuera en el camino (Cámara 2, truncado):
  El tipo de memoria que tienes
  cuando sales de tu casa

Estructura visual (4 tomas, 3 cortes duros, Short 1080x1920 a 24 fps, sin voz, ~11–14 s, cierre en seco para bucle):
1. 0,0–1,3 s (Adentro → afuera): movimiento desde el frame 0, el jugador sale rápido hacia el arco. Texto completo al frente. Música/beat activo desde 0,0 s.
2. 1,3–7,0 s (Afuera → adentro): corte duro al camino exterior. Texto truncado al frente; "a farmear madera:" (y la frase completa) se ve espejado atrás, dentro del arco y bajo la linterna cálida, tapado parcialmente por el personaje. La música se corta a silencio total ~1 s después del corte (~4,5 s de silencio) mientras el jugador actúa confusión en C2 (manos a la cintura, mano en la frente, mirando alrededor, manos a la cabeza).
3. 7,0–9,4 s (Adentro → afuera): vuelve a entrar al salón. Reaparece el texto completo al frente; el texto truncado queda espejado afuera sobre el camino/pradera. La música regresa ~0,3 s después del corte, el personaje recuerda y se gira para volver a salir.
4. 9,4–11,0 s (Afuera → adentro): vuelve a cruzar el arco, el texto vuelve a truncarse, pose de confusión y corte en seco.

Escena real de Minecraft YA EXPORTADA Y OPTIMIZADA (no re-exportar desde cero):
- Save original: C:\Users\Maldonado\AppData\Roaming\PrismLauncher\instances\mc-explainer-film\minecraft\saves\New World (3)\ (MC 26.3, dimensions/minecraft/overworld/region/), coords casa -479 94 -61.
- Blend optimizado listo (0 texturas faltantes, 0 pared de tierra debajo, 0 huecos): C:\Users\Maldonado\.gemini\antigravity\brain\e71f8d5f-b70a-4292-bd22-9ecf840e7ac2\scratch\world\house_world_optimized.blend (74,21 MB; coords centradas en -479, 94, -61 -> (0, 0, 0)).
- Texturas y OBJ fuente en la misma carpeta (tex/, house_hero.obj, mountains_bg.obj) y script reproducible build_optimized_world.py.
- Capas:
  - House_Hero: 33.553 caras (Mineways 14.03.0.0 -headless, Create block faces at the borders: NO, Ymin=92, 357 caras subterráneas borradas).
  - Mountains_BG: 464.444 caras (-68,6% desde 1.477.082), anillo real de 490x480 bloques con los picos nevados, cascada y árboles (sin 29 materiales clutter, sin cuevas profundas, dissolve 1,5° con UVs alineadas al bloque).
- Al iniciar el episodio, copia house_world_optimized.blend + tex/ (o empaca las texturas con Pack Resources) a episodes/ep03-memoria-puerta/blender/.
- Referencia visual previa del encuadre ya probada: scratch/world/preview/wide_blue_sky.jpg, overview_blue_sky.jpg, short_out_to_in.jpg y short_in_to_out.jpg.

Zona elegida y reglas técnicas:
- Arco principal de entrada: 3 bloques de ancho x ~3,5–4 bloques de alto (centro x=0,5, umbral y=-4,0). Tiene un cerco/puerta baja de abeto en el umbral: abrirlo o apartar las hojas centrales en Blender para que el personaje pase sin atravesar nada.
- Cámaras base: Cámara 1 adentro en el salón de alfombra roja (~y=-10,5 mirando a +Y); Cámara 2 afuera en el camino (~y=13,0 mirando a -Y). Ambas con movimiento sutil y sin frenar antes del corte.
- Textos en 3D: dos planos reales con alfa y fuente pixel blanca con contorno oscuro, material de doble cara (sin backface culling) colocados en cada espacio frente a su cámara. Sin rotoscopiado; Blender hace gratis el espejado y la oclusión con el personaje y el arco.
- Estética y reglas: conservar texturas vanilla reales del mundo (salvo que pida Bare Bones), cielo azul tráiler (Dynamic Sky / mc_lib.world) + bruma suave de distancia para que destaquen los picos nevados, luz cálida en la linterna del arco contrastando con el exterior diurno. Personaje Simple Rig rígido (sin codos ni rodillas, face() 2D solo ojos y cejas, cadencia C2, sin motion blur).
- Sonido y montaje: sonidos reales de Minecraft con tools/mc-assets.ps1 (pasos en madera/pasto, valla/puerta de abeto) + beat/música con corte seco a silencio y regreso, todo como clips sueltos en FilmCraft (montaje.py). Pasar check_scene.py antes del borrador y no exportar hasta que lo pida.
skin por defecto de steve. formato corto como el original
Decisiones pendientes antes de animar (pregúntamelas en la etapa 2):
- Confirmar línea 3 exacta del texto ("a farmear madera:" u otra).
- Revisar si conviene añadir árboles/granja cerca del fondo de la toma interior->exterior o basta la pradera y colina actual.

Avanza una etapa a la vez y detente en cada aprobación.
Lo demás lo inventas tú.
