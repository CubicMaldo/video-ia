# Hoja B de CubicTron: lo que falta

Estado: hoja A aprobada y sus 12 recortes (`cutouts/a_*`) actualizados. La hoja B y `cutouts/b_*` siguen con el dibujo anterior. Sin commit.

## Reglas del usuario
- Solo código o software local, sin generadores de imágenes. Conservar el trazo pixelado, tembloroso y hecho a mano.
- Dibujar encima del dibujo anterior: mismo cuerpo, pose y manos. Montar piezas recortadas fue rechazado.
- Guía: `character_sheet_a.png` y `references/ref_character_sketch.png`. La gorra de frente no se rediseña.
- Costuras, dobladillo, mangas y cuello: línea fina, continua y conectada. Nada cortado ni gris.
- Le gustaron las expresiones nuevas (cabeza 3/4), menos SHOCKED, que se rehace.
- Sin atribución de IA en commits ni archivos.

## Cómo correr (desde esta carpeta, W = _wip, B = cubictron)
- `python bposes.py W B` crea `point|shrug|shock|smug_im.png` y `bcmp.png` (antes arriba, ahora abajo).
- `python heads.py W B` crea las seis cabezas `*_im.png` y `heads.png`.
- `python check.py archivo.png` lista trazos sueltos (necesita RGBA: usar `Tie.out()`).
- `cuts.py`: `cut(nombre, imagen, escala, carpeta)` crea recorte y sticker a 2x; K = 365/408 para figuras.

## Pendiente
1. Cabezas: borrar el resto de la boca original bajo la boca de DEADPAN, UNIMPRESSED y BLANK (cerca de x 246-260, y 126-133 del 3/4). En UNIMPRESSED la segunda raya toca la mandíbula: subirla.
2. SHOCKED: quitar la ceja pegada al pelo y separar la boca de la barbilla. Gotas de STRESSED: con punta, ahora parecen aros.
3. SHRUG: la boca parece sonrisa, dejarla plana. Zapato derecho: la costura de la puntera se sale sobre la suela y queda una línea vieja en la suela.
4. POINT: hueco blanco en el nudillo bajo el índice, cerca de (250,167).
5. Montar `character_sheet_b.png` a 2688x1512 como `assemble.py` hace con la A: conservar cabecera, rótulos y línea de suelo; poses a escala K y cabezas a 0.85 aprox.
6. Regenerar los 20 `cutouts/b_*` con `cuts.py`. Revisar de cerca y mostrar al usuario antes de dar por buena la hoja.
7. Al aprobarse, borrar `_wip/`. Los banners siguen con el personaje anterior: solo si el usuario lo pide.
