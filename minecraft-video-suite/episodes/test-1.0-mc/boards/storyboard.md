# Storyboard: "Mundo al revés" (9:16, 40,0 s, 24 fps, 960 frames)

**Idea:** un jugador recibe, uno por uno, los tratos que los jugadores dan a los mobs. Cada escena le quita algo: la dignidad, el pelo y la libertad.
La aldea parece el rescate y es la granja. El último cuadro es un huevo en el aire, igual que el primero.

Estado: **historia aprobada el 2026-12-21**. Lámina visual en `boards/lamina.jpg` (aprobada el 2026-12-21). Animación aprobada el 2026-12-21 (`exports/borrador-animacion-v5.mp4`). Render final: `exports/test-1.0-mc-limpio.mp4`.

## Dirección y de dónde sale

| Decisión | Regla en que se apoya |
| :-- | :-- |
| Bare Bones con `Closest`, cielo azul saturado con horizonte claro, sol suave, `Color Balance` limpio y `Bloom` contenido | `mc-blender-cinematic`, pasos 2, 3, 4, 7 y 8; frames `ss-tournament_0m03s_faro` y `ss-tournament_0m00s_arco` |
| Aldea cálida con gente a la izquierda y casa a la derecha | frame `sw-purge200_0m04s_aldea` |
| Trading hall en penumbra con haz de luz desde arriba | frame `ss-1000players_0m01s_tunel` |
| Cámara casi fija con deriva lenta, una acción por plano y pose final sostenida | `speedsilver-sword4000-style.md` §2.3 y §2.4 |
| Narración en pasado y corte a lo que la voz anuncia | ídem §7.2 y §7.3 |
| Subestimar el desastre y encadenar rescate y revés ("por suerte") | ídem §7.2 y §8.1, punto 1 |
| El huevo pega primero y la voz comenta después | `dimaxxing-style.md` §4.1, V3 (corte a la revelación) |
| Dolly zoom continuo en el gag del pollo | corrección del usuario, 2026-12-21; reemplaza los tres escalones |
| La imagen desmiente la frase y el plano se sostiene | ídem §4.1 (retractaciones) y V2 (mostrar la prueba) |
| Tratamiento visual solo en 4 chistes: cuadros 3, 14, 17 y 19. El resto va en corte normal | ídem §4.1, regla 1 |
| Plano medio de 2,1 s | `speedsilver-sword4000-style.md` §9.1 (mediana de 1,7 a 2,4 s) |
| Emoción por pose y cadencia | `cadencia-variable.md` §4 y §7 |
| Sin texto en pantalla | `AGENTS.md` y el brief piden texto mínimo; ningún chiste lo necesita |
| Un solo momento firma: la salida al trading hall, cuadro 17 | `IMPECCABLE-VIDEO-FLOOR.md` §7 y §9 |

**Verbo de movimiento:** encerrar. El cielo ocupa mucho cuadro al inicio y va desapareciendo: pradera abierta, calle, celda, sala sin cielo.

**Cadencia a 24 fps** (columna de cine de `cadencia-variable.md` §2): `C1` = hold 1, `C2` = 2, `C3` = 3, `C4` = 4, `C6` = 6. La cámara, los huevos y las partículas van en todos los fotogramas. Sin *motion blur*.

## Personajes

- **Jugador:** `Simple Player`, skin Steve de Bare Bones. Desde el cuadro 7 queda calvo (misma skin con el pelo pintado de color piel) hasta el final.
- **Pollo:** apunta con el ala derecha. Ceño, párpados y pico del rig no se tocan.
- **Cerdo jinete:** monta a otro jugador (skin Alex) con montura y caña con zanahoria.
- **Oveja:** lleva la tijera frente al hocico.
- **Aldeano:** el mismo en todos los cuadros, con brazos separados para remar y romper.
- **Vecino:** `Simple Player` con bloques de lana marrón apilados como pelo de años, hasta los hombros, y telarañas.

## Cuadros

La columna "Frase" es el ancla para retemporizar. Cada cuadro empieza donde lo indica su frase y acaba en una pose que se puede estirar.

### Acto 1. Pradera

| # | Tiempo (frames) | Frase | Pose y composición (foco) | Cámara | Acción y pose final | Cadencia | SFX | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | 0,0–1,6 (1–38) | Voz desde 0,6: "El primer huevo…" | Jugador de cuerpo entero camina hacia cámara; dos tercios de cielo. El huevo ya vuela detrás de él (foco: huevo) | Frontal, 35 mm, retrocede despacio | Impacto en la nuca a los 0,5 s, la cabeza se va hacia delante. Final: rígido, un pie adelantado | `C2`; `C6` en el impacto (shock, 2 poses) | Golpe de huevo | Sin corte |
| 2 | 1,6–3,5 (39–84) | "…le pareció un accidente." | Jugador de espaldas en primer término, una mano en la nuca. Al fondo, un pollo solo picotea (foco: pollo) | La misma toma del 1: avanza hasta el hombro y pasa de 35 a 50 mm mientras él gira | Se da la vuelta con la mano en la nuca, busca a los lados y encoge los hombros. El pollo tira el huevo y se pone a picotear antes de que lo mire. Final: Steve se voltea y camina hacia cámara | `C2` (curioso) | Cacareo suave | Corte |
| 3 | 3,5–5,3 (85–127) | "El segundo…" | El pollo se endereza, de frente y en contrapicado, con una mata de pasto a su derecha (foco: ala con el huevo) | Dolly zoom continuo: la cámara avanza y el lente se abre; no se detiene hasta el corte | Echa el ala atrás y la sostiene. Final: ala atrás, cuerpo inclinado, quieto | `C1` (la cámara avanza hacia él y en doses se ve trabado) | Subida grave con el avance; silencio antes de tirar | Corte en acción |
| 4 | 5,3–7,1 (128–170) | "…ya venía apuntado." + silencio de 0,5 s | Cara y torso del jugador, que justo se vuelve (foco: cabeza) | Frontal, 70 mm, fija | Huevo en la cara en 5,7. Caen dos más mientras se desploma de espaldas y sale por abajo. Final: solo cielo y un pie en alto | `C6` en el golpe; caída `C2` | Un golpe; los otros dos huevos, salpicaduras leves | Corte |
| 5 | 7,1–9,3 (171–223) | "Estaba en un mundo donde los que jugaban…" | Plano general: el jugador se sienta en el pasto, abajo a la izquierda. Entra por la derecha otro jugador trotando con un cerdo sentado en los hombros (foco: cerdo) | Lateral baja, 28 mm, deriva | La pareja cruza siguiendo la zanahoria que cuelga delante. Final: centrados | Cerdo y montura humana `C2`; protagonista `C6`, una pose (no lo cree) | Botas al trote, gruñido | Corte |
| 6 | 9,3–11,2 (224–268) | "…eran los mobs." | El humano montado queda frente al protagonista; el cerdo mira al frente, erguido (foco: saludo) | Plano medio de los dos, deriva mínima | El humano saluda sin ganas; el cerdo sacude la caña y pasan de largo por detrás. El protagonista los sigue y se da la vuelta. Final: de espaldas a la derecha del cuadro | `C2` | Chasquido de rienda | Sin corte |
| 7 | 11,2–13,3 (269–319) | "Una oveja lo esquiló…" | Perfil: jugador de pie mirando cómo se alejan. Detrás, muy pegada, la oveja con la tijera (foco: tijera) | La misma toma del 6 | La oveja entra por la derecha cuando la pareja ya salió. Dos tijeretazos. El pelo sale como bloque de lana marrón. Final: jugador calvo, sin moverse | `C2`; `C6` en el segundo corte (shock) | Dos tijeras y "pop" | Corte |
| 8 | 13,3–15,1 (320–362) | "…y se quedó con la lana." + silencio de 0,4 s | Jugador calvo de frente, centrado. Detrás, la oveja se va con la lana en el lomo (foco: calva) | Frontal, 70 mm, empuje mínimo | Se lleva las dos manos a la cabeza y palpa. Final: manos sobre la calva | `C3` (inseguro) | Pasos de pezuña | Corte |

### Acto 2. Aldea

| # | Tiempo (frames) | Frase | Pose y composición (foco) | Cámara | Acción y pose final | Cadencia | SFX | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 9 | 15,1–17,2 (363–412) | "Por suerte encontró una aldea." | De espaldas, pequeño, en la entrada: camino, casas y campana. La imagen más cálida del video (foco: aldea) | General, 28 mm, sube apenas | Corre con los brazos en alto. Final: frena con los brazos abiertos | `C3` → `C2` (recupera la confianza) | Campana, música abierta | Corte |
| 10 | 17,2–18,9 (413–453) | "Lo recibieron con un bote," | De perfil, brazos abiertos para un abrazo. Un bote entra por la derecha arrastrándose, con el aldeano al remo (foco: proa) | Lateral, 35 mm, fija | Lo ve venir, se da la vuelta para huir y la proa lo recoge por detrás de las piernas; cae sentado mirando al frente. Final: sentado, tieso | `C2`; `C3` en el choque; caída `C1` | Madera contra madera | Corte |
| 11 | 18,9–21,0 (454–504) | "aunque no había agua cerca." | Bote de lado sobre el camino de tierra, seco hasta el horizonte. El aldeano rema muy serio; el jugador va tieso (foco: remos en la tierra) | Lateral a ras de suelo, 35 mm, fija | Avanza poco con cada palada y levanta tierra. Otro aldeano lo ve pasar y gira la cabeza. Final: el bote casi sale de cuadro | Aldeano `C4` (peso); jugador `C2` | Remo raspando grava | Corte |

### Acto 3. La celda

| # | Tiempo (frames) | Frase | Pose y composición (foco) | Cámara | Acción y pose final | Cadencia | SFX | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 12 | 21,0–23,7 (505–569) | "El paseo terminó entre cuatro paredes." | Cenital: hueco de un bloque, bote dentro, jugador al centro (foco: jugador) | Cenital fija | El aldeano rompe el bote y pone tres bloques, uno por palabra: "cuatro", "pa-", "-redes". Final: cuadrado cerrado, el jugador mira arriba | Jugador `C3` (asustado) | Tres bloques. La música se corta en el último | Corte |
| 13 | 23,7–25,6 (570–613) | "El aldeano miró su oferta," | De frente: el jugador tras una mesa de crafteo, con un bloque de tierra en la mano. El aldeano, de espaldas, a la derecha (foco: tierra) | Frontal, 50 mm, fija | Ofrece la tierra. El aldeano se inclina, mira y se endereza. Final: el jugador empuja la tierra un poco más | Jugador `C3`; aldeano `C2` | "Hmm" corto | Continúa |
| 14 | 25,6–29,3 (614–702) | "le rompió la mesa y se la volvió a poner," + silencio de 0,9 s | Mismo encuadre exacto. Solo cambian la mesa y el objeto: tierra, palo, huevo (foco: mano) | Fija, cortes de salto | Tres vueltas: golpes con grietas `destroy_stage` y partículas planas, rompe, pone de una vez, aparece otra oferta. Con el huevo, los dos lo miran un instante. Final: la mesa reaparece | Aldeano `C2`; jugador `C6` en cada oferta | Romper y poner tres veces, cada vez más seguidas | Corte |
| 15 | 29,3–31,2 (703–748) | "hasta que salió un diamante." | Primer plano: la mano levanta un diamante (foco: diamante) | 70 mm, fija | Detrás, el aldeano pega un brinco y queda con los brazos arriba. El jugador mira el diamante, extrañado. Final: aldeano en puntas | Aldeano `C1` (euforia); jugador `C2` | "Pop" y silencio | Corte |

### Acto 4. Remate

| # | Tiempo (frames) | Frase | Pose y composición (foco) | Cámara | Acción y pose final | Cadencia | SFX | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 16 | 31,2–33,2 (749–796) | "Le pagó una esmeralda y le prometió…" | De frente, como el 13. Sobre la mesa hay una sola esmeralda (foco: esmeralda) | Frontal, 50 mm, empieza a retroceder | El aldeano guarda el diamante y le da dos palmadas en la calva. Final: jugador con la esmeralda en alto, orgulloso | `C2` ambos | Ítem, dos palmadas | Sin corte |
| 17 | 33,2–35,4 (797–850) | "…que era temporal." + silencio de 0,6 s | **Momento firma.** El retroceso sale de la celda y descubre filas de celdas iguales con jugadores calvos y un aldeano frente a cada una (foco: su celda, que encoge) | Retroceso continuo de 50 a 28 mm | A la vez, en toda la sala, los aldeanos rompen y ponen mesas. Final: el protagonista baja la esmeralda | Fondo `C2` constante; protagonista `C6`, una pose (revelación) | Mesas a destiempo, eco | Corte |
| 18 | 35,4–37,7 (851–904) | "El vecino llevaba ahí desde la beta." | Por la ventana con barrotes: el vecino inmóvil, enterrado en su propia lana, telaraña del brazo al muro y enredadera en los pies (foco: vecino) | Sobre el hombro del jugador, 70 mm, empuje lento | No hace nada durante la frase. En "beta" gira la cabeza hacia él. Final: se miran | Vecino `C4` (peso, años); protagonista quieto | Un crujido de lana al girar | Corte |
| 19 | 37,7–40,0 (905–960) | Silencio | Frontal de las dos celdas, muro al centro: lana a la izquierda, calva a la derecha. Termina en primer plano del jugador (foco: huevo sobre la calva) | Abre fija y se cierra sobre el jugador entre 38,3 y 39,0 | Se miran. El vecino levanta la vista antes que nadie. El protagonista vuelve a levantar la tierra. El huevo entra grande por arriba, él levanta la cara y el huevo queda casi en cámara lenta. Final: huevo a punto de tocar | `C3` ambos; `C6` al ver el huevo (shock); huevo en todos los fotogramas | Silbido que baja y se frena con el huevo. Corte antes del golpe | Bucle: el golpe suena en el cuadro 1 |

## Arcos

- **Cabeza:** huevo en la nuca (1), huevo en la cara (4), esquilado (7), palmadas en la calva (16), huevo de vuelta (19).
- **Brazos del jugador:** en alto por alegría (9), abiertos para un abrazo (10), ofreciendo tierra (13), esmeralda en alto (16), tierra otra vez (19).
- **Lana:** la oveja se la lleva (8) y el vecino muestra lo que pasa si nadie vuelve a esquilar (18).

## Sonido

- SFX reales sobre acciones visibles, sin camas en loop. En el cuadro 4 suena un solo impacto y los otros dos huevos quedan muy por debajo (`AGENTS.md`, regla 8).
- Música: un tema solemne de documental que entra en el cuadro 5, se abre en el 9 y se corta en el 12. Desde ahí, solo sala y efectos. Va entre 9 y 14 dB bajo la voz (`speedsilver-sword4000-style.md` §10).
- `assets/music/` está vacío. Hay que elegir un tema con licencia antes del montaje; sin él, el video va solo con SFX.

## Riesgos de producción

- **Cuadro 5:** el cerdo sobre los hombros debe leerse en 2 s. Se comprueba en el frame clave; si no se lee, el cerdo pasa a la espalda del humano en cuatro patas.
- **Cuadro 17:** la sala es la escena más pesada. Se instancian unas 24 celdas con dos ciclos de animación.
- **Cuadro 11:** en juego, el camino de aldea está más bajo que el pasto y puede atascar el bote. Aquí va todo el recorrido por el camino.
