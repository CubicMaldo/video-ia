# Storyboard: «La primera regla de The Sift» (9:16, 104,5 s, 30 fps)

**Idea:** Steve sigue la regla de que lo bonito mata y huye del mob más bonito. El Blub le salva la vida, él baja la guardia y descubre que la regla era cierta.

Estado: aprobado el 2026-12-23. **Del cuadro 5 al 17, rehecho el 2026-12-24** por petición del usuario (coherencia de espacio e historia); pendiente de aprobar en el borrador. Principio, claves, final y recorrido de cada toma: `boards/lamina-1.jpg` en adelante.

## Dirección

- **Mareas (no hay día y noche):** datos de `data/the_sift/timeline/sift_tides.json`. Ciclo thrive → flow → endure, 8400 ticks (7 min) cada una, con cambio en unos 3 s.

  | Marea | Cielo | Niebla | Luz | Planos |
  | :-- | :-- | :-- | :-- | :-- |
  | `thrive_tide` | `#60d5c8` turquesa | `#9ed5c0` | plena | 1–6, 10 y 20 |
  | `flow_tide` | `#f7cfe0` rosa pálido | `#c9eff1` | plena | 22, 13 y 16 |
  | `endure_tide` | `#176db5` azul | `#0d3d78` | 0,6 y azulada (`#66aaff`); se puede dormir | 8, 9 y 19 |
- **Cielo y niebla:** el skybox y el fog del propio mod (referencia `17.webp`), no uno genérico. No hay imagen de skybox: el mod lo dibuja con código (`SiftProceduralSkyRenderer`, `ThriveSkyColors`, `SiftAtmosphericFogMixin`, `restore_tide_sky.fsh`), así que los colores y la niebla salen de ahí.
- **Luz:** las capturas del usuario llevan visión nocturna, salvo `18.webp` (cueva tal cual). Fiel a los colores y al ambiente del juego, pero la cueva se aclara lo suficiente para leer a Steve, Frijol y el Dark Sniffer en un teléfono.
- **Terreno real:** se toma de un mundo generado por el mod (Coral Meadow arriba y la cueva de Corrupted Sift para el Dark Sniffer), como se ve en el juego. No se arma a mano. Texturas: `assets/texturepacks/BareSift/` y Bare Bones.
- Abre ya en The Sift. El cuadro 2b vuelve atrás al portal de la Ciudad Antigua (a oscuras, azul y negro) y salta a la pradera rosa. Solo el último plano es la casa de Steve, en colores apagados. Steve sale por el portal principal de la pradera.
- Bloques del mod en Bare Bones: suelo y hierba coral, cielo según la marea, troncos verde oscuro, charcos magenta y cian (`references/the-sift/mod-mielon/`).
- El Blub se mueve a saltos en `C3` y no cambia de cara; Steve en `C2`, `C6` en los sustos. Sin *motion blur*.
- **Equipo de Steve y casa (cambio del usuario, 2026-12-23):** casco y pechera de diamante puestos en todos los cuadros, también dormido (9 y 18); sin pantalón ni botas. Cejas y ojos a la vista bajo el casco. Lo que saque y tenga versión de diamante va en diamante: la pala del 13. La manzana del arranque es dorada. Cuerno, bayas y bloques quedan como son. La casa del 18 es la de `ep03-memoria-puerta`, copiada.
- El Blub mide medio bloque; el Dark Sniffer ocupa el cuadro entero. El contraste es el chiste.

## Cuadros

| # | Tiempo | Composición (foco) | Cámara | Inicio → clave → final | Voz / SFX | Sale |
| :- | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | 0,0–1,6 | Steve agachado a la orilla, la manzana dorada en el charco y el rótulo debajo, sin taparse (manzana) | Picado abierto, leve avance | Mano bajando → cae la manzana dorada y se quema con llamas y humo → la mano se retira de golpe | «Primera regla de The Sift…» | Sigue |
| 2 | 1,6–3,6 | Mismo encuadre: Steve agachado, la manzana a medio hundir, el rótulo (cara) | Baja un poco hacia la cara | Mira la manzana → traga → mira a cámara | «…lo bonito te mata.» | Corte |
| 2b | 3,6–11 | Ciudad Antigua: Steve de espaldas con el cuerno y, arriba, el marco apagado (Singer) | Un solo sitio de cámara: cerrada sobre Steve, sube con los aros del cuerno hasta el Singer, baja un momento a Steve y vuelve | Mira a los lados, toma aire y sopla, con los bloques `sonorous_deepslate` en modo cuerno → pasan a modo nota uno por uno y el marco se enciende → el Singer sale del centro del piso del portal, como en el mod: un brazo, el otro, la cabeza, se sacude; Steve se echa atrás; el Singer se apoya, salta y cae con sacudida | «…soplé un cuerno…» / cuerno | Sigue |
| 2c | 11–15 | Los ocho `sonorous_deepslate` en modo nota; rayos rojo, naranja, amarillo, verde, cian, azul, morado y rosa (rayos) | Misma toma: el zoom abre con el impacto y sigue nota a nota | El Singer canta; cada golpe de Steve enciende un rayo, en el orden 0, 2, 6, 5, 4, 1, 3, 7 → el Singer se hunde en el suelo → Steve, pequeño, ante los ocho fijos | «…toqué ocho notas…» / ocho notas | Corte |
| 2d | 15–17,6 | El marco lleno de cian, Steve pequeño delante (portal) | Frontal que avanza y lo cruza con él | Destello que lo echa atrás y le hace cubrirse la cara → mira arriba → se gira a cámara y se encoge de hombros → se vuelve y entra de un salto | «Entré, claro.» / zumbido | Corte al color |
| 3 | 17,6–22,4 | Pradera rosa enorme, Steve diminuto (Steve) | General que avanza | Camina de puntas → esquiva una flor → codos pegados | «Aquí el pasto es rosa…» | Corte |
| 4 | 22,4–26,2 | El Blub asoma entre la hierba (Blub) | A ras de suelo | Se mueve la hierba → asoma → saltito al frente | «Entonces salió esto.» | Corte |
| 5 | 26,2–30,5 | Steve y Blub, un bloque entre los dos (hueco) | Lateral, al norte | Se miran → el Blub salta → Steve huye a la izquierda y el Blub sale detrás | «Corrí.» | Corte |
| 6 | 30,5–40,7 | Las dos orillas del charco a la vez (charco) | Diagonal desde la orilla oeste, una toma | Steve llega de la orilla este y salta el charco → se cree a salvo mientras el Blub llega a esa misma orilla → cruza de espaldas, se sacude encima de Steve → Steve huye a la izquierda | «Puse un charco de por medio… casi me mata.» | Corte |
| 8 | 40,7–44,3 | Refugio al oeste del charco, de noche; por el hueco se ven el charco y el Blub que viene (hueco) | Desde dentro, al este | Ve al Blub → tapa abajo → le pone el último bloque en la cara → se sacude las manos | «…sin puertas ni ventanas.» | Corte |
| 9 | 44,3–49 | Desde arriba: Steve dormido en una cama amarilla con el Blub encima (Blub) | Alta, inclinada 30° para que se vea la cama entera | Respira → despierta → grita y lo lanza → arrinconado en la cabecera, el Blub se vuelve a subir y ladea la cabeza | «…sentado en el pecho.» | Corte |
| 19 | 49–56,3 | El cuarto del 8 (Blub) | La del 8, que se cierra con el paseo | Lo saca por el hueco → tapa → se sacude las manos, suspira y camina despacio hacia cámara, medio dormido → al avanzar queda a la vista el Blub, sentado detrás → sonríe, nota algo, gira la cabeza despacio → respingo en su sitio, un paso corto y mirada resignada a cámara | «…ya estaba adentro otra vez.» | Corte |
| 10 | 56,3–66,7 | Mañana, el mismo charco (talón, y luego los dos) | Plano medio al norte que se acerca y se queda con ellos, sin cortar | Camina de espaldas pidiéndole que no lo siga → pisa hacia el líquido → el Blub muerde el pantalón y tira: la pierna se le va, cae sentado de golpe → mira el charco y al Blub → duda → le ofrece una baya → corazones → lo acaricia y sonríe | «Me salvó de pisar el mismo charco… Le puse Frijol…» | Corte |
| 20 | 66,7–69 | Pradera, el charco queda atrás (los dos) | Lateral que los acompaña a la derecha | Mismo paso → un brinco a la vez | «Caminamos todo el día…» | Corte |
| 22 | 69–72,3 | Boca enorme de la montaña hueca, ellos diminutos (boca) | General que los sigue | Se paran → se miran → entran de la luz a la sombra | «…hasta una montaña hueca.» | Corte |
| 13 | 72,3–92 | **Momento firma:** merienda, encuentro, boca y trago en una sola toma, con la luz de fuera a la espalda (los dos → Sniffer → Frijol) | Frontal; retrocede, se desplaza y vuelve, sin cortar | Comen bayas → tres pisadas → se apaga la luz sobre ellos y miran arriba → llega y ruge → Steve con la pala delante de Frijol → se tapa los ojos → Frijol crece y se lo traga → Steve mira entre los dedos → eructo con musgo | Pisadas / «Ahí vivía eso… La regla estaba perfecta.» | Corte |
| 16 | 92–101 | Portal de la pradera (Frijol) | Diagonal, una toma | Le explica con la palma → caricia → entra él primero → Frijol solo, orejas caídas, mira a cámara → salta detrás → las partículas caen y queda el portal solo un instante | «Crucé yo solo.» | Corte |
| 18 | 101–104,5 | Casa de `ep03` de noche: Frijol en la cama, a la vista sin las trampillas del pie; Steve en el piso (cama) | Fija, desde la esquina | Frijol ronca y Steve lleva 2/3 de segundo quieto, incómodo → se mueve acostado como si no pudiera dormir: se voltea a un lado, al otro → se rinde boca arriba y mira a cámara | «La cama es suya.» | Corte 0,25 s |

## Giros por tiempo

0 la regla · 4 el ritual · 18 la pradera · 22 aparece el Blub · 35 cruza lo que mata · 44 está dentro del refugio · 53 vuelve a estar dentro · 60 le salva la vida · 76 el Sniffer · 86 se lo traga · 97 Steve entra solo · 100 Frijol lo sigue · 101 la cama.

## Riesgos

- La lámina solo prueba poses fijas: la salida del Singer, el nado del Blub y las vueltas de Steve en el 18 se juzgan en el borrador.
- El trago del 13 se ve entero: el tamaño del Blub cambia de golpe y se juzga en movimiento.
