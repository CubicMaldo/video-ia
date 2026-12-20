# Storyboard — test-02-mc · Tienes 1.5 segundos (y basta con correr)

**Estado:** pendiente de visto bueno ([`STORYBOARD-GATE.md`](../../../../_shared/STORYBOARD-GATE.md)).

**Lámina (Canva):** mediaId `MAHePYFoh_0` (`AaKR2jUgf45sTwgCfcrKPw-AaKR2jUgGIKREsxDo-dCCw.jpg`, 1088×1456). Canva no devolvió el enlace "Open generated image".

Donde la lámina y la tabla difieran, manda la tabla (sale de `script.md`).

| # | Tiempo (s) | Pose y composición | Cámara | Acción hasta el siguiente | Texto en pantalla | SFX | Transición de salida |
| :- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | 0.0–2.5 | Creeper de espaldas en primer término; al fondo el jugador tala un roble. Foco: el Creeper. | S1: gran angular 24 mm a ras de hierba, deriva lateral lenta | El Creeper camina hacia el jugador | `1.5 SEGUNDOS` / `para salvarte` | `whooshes/deep-whoosh-1` al 0.0; hachazos `ui/click_003` | Corte |
| 2 | 2.5–4.3 | El Creeper llega a 3 bloques, se detiene y se agacha (anticipación). | S2: sobre el hombro del Creeper, 35 mm | Se hincha; el jugador oye el siseo | `3 BLOQUES` (flecha al Creeper) | `ui/click_002` al 3.0; `ui/switch_001` al detenerse | Corte |
| 3 | 4.3 | Jugador en plano medio, se encoge al oír el siseo (pose inicial). | S3: plano medio, 34 mm | Anticipa y salta | `MECHA 1.50 s` · `CÁMARA LENTA ×4` (barra hasta 10.5) | `risers/dark-riser` desde 4.3; siseo con pitch −3 st | Continuo (mismo plano) |
| 4 | 5.3 | En el aire, girando 180° (pose clave). | S3 | Completa el giro y cae | Barra de mecha | Siguen riser y siseo | Continuo |
| 5 | 6.0–7.0 | Aterriza paralizado, brazos arriba, tiembla (pose final). | S3 | Se queda congelado | Barra de mecha | Siguen riser y siseo | Corte al contraplano |
| 6 | 7.0–10.5 | Desde detrás del jugador: Creeper de frente, hinchado, parpadea cada vez más rápido; último frame en blanco. | S4: contraplano 38 mm, dolly-in | La mecha llega a cero | `0.00 s` | `ui/tick_001` acelerando; riser al máximo | Flash blanco de 2 frames |
| 7 | 10.5–13.5 | Choque partido: Creeper arriba, jugador abajo, sobre el freeze de S4 desenfocado y oscurecido. | Freeze de S4 | Mantiene el choque | `43 Daño` / `20 Vida` | Una explosión `impacts/` con pitch −5 st; `ui/switch_001` al chocar | Rebobinado |
| 8 | 13.5–14.3 | Encuadre del panel 6 en reversa. | S4 en reversa ×4 con glitch | Vuelve a la ignición | `OTRA VEZ` / `pero corre` | `whooshes/backwards-whoosh`; `ui/glitch_001` | Corte |
| 9 | 14.3 | Jugador dentro del anillo de 7 bloques, se inclina y arranca hacia cámara (pose inicial). | S5: picado alto 24 mm, sube | Esprinta hacia el borde | Barra de mecha | `whooshes/melee-combat-whoosh` al arrancar | Continuo |
| 10 | 17.2 | Cruza el anillo (pose clave); el Creeper se desinfla y deja de parpadear. | S5 | Se aleja, se detiene y se gira | `7 BLOQUES` (flecha al anillo, desde 16.5); barra `0.79 s` → `CANCELADA` | `ui/media-game-fx-short-uplifting` al cancelar | Corte |
| 11 | 19.3–22.5 | Salta con un brazo arriba (pose final); Creeper pequeño al fondo, mira a los lados. | S6: contrapicado heroico 50 mm | El plano continúa | — | `ui/pop-up-sound` en el salto | S6 se desenfoca y oscurece |
| 12 | 22.5–27.0 | Tarjeta final: polaroid del Creeper, grande y centrada, sobre S6 desenfocado. | S6 continúa | Fin | `CREEPER` · `Mecha 30 ticks` · `Daño 43` · `Huye a 7 bloques` | `ui/drop_002` + `ui/click_002` por fila | Fin |

Música: "Suspense and Tension-stem-10-30sec" de 3minutetunes, CC BY 3.0 (https://www.jamendo.com/track/1172858), cama a −24 dB.
