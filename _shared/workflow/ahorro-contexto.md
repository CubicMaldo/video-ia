# Gastar menos sin bajar la calidad

Módulo del [flujo común](../WORKFLOW.md). Referencia de disciplina de costos para la sesión principal y subsesiones largas.

Medido el 2026-12-22 con `token-report.py` (en equivalente a tarifas de API): `ep02-golem-3-bloques` costó unos 52 USD, parecido a `test-1.0-mc` (~50), y `ep04-sift` ~181 USD por rehacer animación tras ver fallos tarde. La mitad fue **contexto nuevo** (lecturas y conversaciones guardadas otra vez), el 30 % relectura y el 20 % texto escrito. Un token nuevo cuesta ~40 veces más que uno releído. Render, revisiones y aprobaciones no se recortan; se recorta la repetición.

- **El modelo se elige al abrir la subsesión y no se cambia dentro.** Cada cambio vuelve a guardar la conversación entera: cuatro cambios costaron 5,2 USD en `ep02` (10 %). Para usar otro modelo, cierra el bloque y ábrelo en la subsesión siguiente.
- **Una corrección, una sola sesión.** Se escribe en la subsesión abierta del bloque. No se bifurca ni se abre un chat lateral para corregir. En animación, la lista de cambios de un borrador va entera a una sesión nueva, `3 Cambios vN`.
- **Animación por secuencias, con lectura corta** (reglas en «Sesiones» de `_shared/WORKFLOW.md`). Medido el 2026-12-26 en las tres sesiones de animación de `ep04-sift`, 155 de sus 177 USD:
  - Cada sesión arranca con ~102k tokens. Abrir otra cuesta ~0,5 USD; compactar, de 0,5 a 1 USD, y casi siempre deja 110–170k. Por eso se abre otra en vez de compactar, y por eso no se parte plano por plano.
  - Cerca del 60 % de lo que devolvió la terminal era código y documentos. Se lee la función que se va a usar, no el archivo.
  - Ocho subagentes costaron 59 USD, con picos de 233–367k: repartir sin recortar la lectura no ahorra. Para animar no se usan.
  - **Meta:** picos por debajo de 200k y menos de 1,7 USD por segundo de video, que es lo que costaron `ep02` y `ep04`. Se comprueba al cerrar el episodio con `token-report.py`.
- **Una subsesión por bloque, leyendo solo el módulo de su bloque** (ver «Qué lee cada bloque» en `_shared/WORKFLOW.md`). En `ep04-sift`, la sesión de animación llevaba 22,9 USD y 368k tokens antes de pasar de la lámina; por eso storyboard y animación van separados.
- **La principal no repasa el trabajo de las subsesiones.** Comprueba `brief.md` y que existan los archivos entregados; no vuelve a leer guion, escena ni montaje.
- **Tras una pausa de más de una hora**, la conversación se guarda otra vez entera. Si el bloque estaba cerrado, abre la subsesión siguiente en vez de reanudar la vieja.
- **Colab sin máquina:** `colab-render.ps1` ya reintenta 3 veces. Si falla al crear la máquina, no lo lances igual otra vez: pregunta una sola vez si se pasa a otra GPU.
- **Primero la librería.** Busca la pieza en `docs/PIEZAS.md` antes de crearla. Lo aprobado ya no hay que probarlo de cero.
- **Un comando por revisión.** Si vas a escribir por segunda vez el mismo script temporal, conviértelo en herramienta.
- **Una imagen por revisión:** lámina, tira de planos o contact sheet. Después, a tamaño completo, solo los cuadros dudosos. Un defecto visible se mira siempre de cerca.
- **Junta lecturas y comprobaciones** independientes en una sola llamada, y filtra la salida de los programas.
- **Rehacer solo lo que cambió**, y confirmar con una medida que lo demás sigue igual.
- **Lo que no se ahorra:** calidad del render final, `check_scene.py`, `qa-export`, comparar el render de Colab con el borrador, y las aprobaciones del usuario.
- **No ahorrar en Historia:** Historia representa solo `~7%` del costo total (`3,9` vs. `52 USD` en `ep02`), mientras arreglar un guion flojo en Animación cuesta `~45%`. Mantén el modelo más fuerte en Historia y usa, cuando aporte, un segundo modelo/subagente fresco para ganchos alternativos y crítica ciega.
- **Regla de los 2 fallos → automatización:** todo defecto que el usuario corrija dos veces pasa a una comprobación automática (`check_scene.py`, `hf-check.mjs`, `qa-export.ps1` o script de la suite).
- **Una corrección no se repite:** al recibirla se busca el mismo defecto en todo el video, se arregla en la pieza común que lo causa y se deja una comprobación que falle con la versión anterior y pase con la nueva.
- **Higiene de Git y MCPs:** nunca guardar renders, cachés ni binarios pesados en git; mantener los **MCPs aislados al proyecto** (`.mcp.json` / plugin local, nunca globales) y preferir conexión por bridge/CLI (`open-suite.ps1`) sin auto-abrir proyectos viejos.
- **Refactorizar sin perder calidad:** si una pieza aprobada pasa a la librería (`docs/PIEZAS.md`), comparar la huella/resultado antes y después; si no es idéntica, no entra.
