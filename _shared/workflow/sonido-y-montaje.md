# Reglas de Voz, Sonido, Timeline, Subtítulos y Render

Módulo del [flujo común](../WORKFLOW.md). Léelo en los bloques **4 Sonido** y **5 Montaje y render**.

## Voz
- Sin inhalaciones: la frase corta limpio, queda silencio y sigue la próxima. Se corrigen en la misma toma con `voice-clean.py`, porque regenerarla cambia los tiempos.
- Se monta en el timeline, nunca pegada al video con ffmpeg.
- Antes de generarla se compara el guion con el borrador aprobado: el ritmo cambia al animar, y hay frases que sobran, faltan o ya no caen en su acción. La narración acompaña toda la acción, sin espacios muertos: una pausa de más de 1 s solo si ahí suena algo o hay un gag *(decisión del usuario, 2026-12-24)*.

## Timeline editable *(decisión del usuario, 2026-12-22)*
- **Con Blender, el render corre mientras se edita** *(decisión del usuario, 2026-12-24)*. La animación se cierra con visuales sencillos; aprobado el borrador, el agente propone una lámina con la calidad final, y al aprobarse esa lámina el render sale en Colab en segundo plano. Pasos en el `WORKFLOW.md` de la suite. En los demás motores vale la regla siguiente.
- **Se edita con el borrador y se renderiza al final.** Sonidos, subtítulos y cortes se cierran sobre el borrador aprobado; el render final se lanza después, una sola vez, y ocupa su lugar.
- El render final tiene los mismos cuadros, fps, tamaño y nombre que el borrador limpio. Antes de cambiarlo, FilmCraft guardado y cerrado. No se importa como clip nuevo ni se vuelve a montar nada.
- Un cambio de animación se hace antes del render final: se rehace el borrador y se actualiza el video del timeline. Si cambian los tiempos, se dice qué sonidos y cortes hay que mover.
- El proyecto de FilmCraft nace con el borrador aprobado, no al final. Todo lo que se añade después va ahí, en piezas sueltas que el usuario puede mover, cortar o borrar sin ayuda. Nunca una mezcla de sonidos en un solo archivo.
- Los cortes del usuario mandan. `montaje.py` lee los de las pistas Render y Voz del proyecto guardado, coloca cada sonido en el cuadro de su golpe y solo rellena pistas vacías.
- Si el usuario recorta el video después, se recolocan voz, sonidos y subtítulos, sin tocar sus cortes. Un error en un corte suyo se avisa; no se corrige sin permiso.
- Antes de usar `montaje.py`, el proyecto tiene que estar guardado. Al terminar se vuelve a abrir en FilmCraft.

## Sonido
- Primero los sonidos y al final la voz *(decisión del usuario, 2026-12-24)*. Las capas de sonidos propios y externos se hacen seguidas y se entregan juntas, cada una en sus pistas, con una sola aprobación *(2026-12-25)*. Cada sonido responde a algo que se ve. Sin camas en bucle.
- **Silencios con intención y balance música ↔ SFX:** conservar pausas dramáticas o cómicas previas al remate. En piezas guiadas por pulso musical (*launch films* o ediciones al *beat*), elegir la pista y marcar cortes/impulsos **antes** de pulir micro-animaciones. Cuando suena música, bajar los SFX (~`−6 dB`) y dejarlos intactos en los tramos sin música. Al encimar dos golpes simultáneos, medir el pico sumado y atenuar la capa redundante (`−3,5` a `−7 dB`) en lugar de saturar.
- **Cortar solo cuando cambia la idea y prueba mute vs. sonido (`@olisandrosalvatierra`):** no cortar en todos los golpes (eso parece un interruptor de luz); reservar el corte al cambio de idea y evitar retrasos de `0,26–0,50 s` respecto al beat. En QA, revisar primero mudo y luego con sonido: si se siente igual, la música está de adorno.
- **Archivos enlazados dentro del episodio:** copiar o enlazar música/audio externo en `episodes/<ep>/edit/` (nunca dejar el timeline apuntando a `Downloads/` ni carpetas temporales). Si el usuario ya editó el timeline manualmente, **su versión manda**: no regenerar ni vaciar pistas.
- **Licencia verificada o doble export:** uso libre o licencia registrada. Si un video lleva música provisional sin licencia (p. ej. de referencia), marcarla como `PROVISIONAL: sin licencia` y exportar **también** una versión limpia (`_sin-cancion.mp4`) con los mismos SFX para añadir audio desde la biblioteca de cada app. Si no hay música con licencia y no se pide provisional, no se pone y se dice.

## Subtítulos
- El mismo texto del guion, de una a tres palabras por golpe, siguiendo la voz. Sin tapar caras, manos, producto ni acción.
- **Destacar el verbo/pivote de sentido (`@olisandrosalvatierra`):** usar 1 sola familia legible en móvil variando peso/escala/color; resaltar la palabra que cambia el significado (p. ej. `facturé` vs. `gané` en *«100 mil»*), no siempre el número por reflejo, y no mostrar el resultado antes de terminar la pregunta.
- El estilo es uno por canal, en `assets/subtitulos.json`, y sale de sus referencias.
- Los gráficos extra se proponen; no se hacen sin permiso. Al proponer uno, di en qué frase entra y qué remata: el aviso de `test-1.0-mc` funcionaba en la promesa del aldeano, no en la llegada a la aldea.
- Si el usuario ya tocó el timeline, pídele que guarde y trabaja sobre su versión. Sus cambios no se reemplazan.

## Render en la nube
- No se lanza hasta que la edición esté aprobada (o en Blender, tras aprobar la lámina final).
- Decir siempre si ya se lanzó y avisar cuando termine. A los tres fallos seguidos, parar y avisar.
- Las sesiones viejas se avisan; no se cierran sin permiso.

## Entrega
- **IMPORTANTE — Marca de agua del canal obligatoria antes de exportar** *(decisión del usuario, 2026-12-26)*: confirmar que el `@` o marca del canal (p. ej. `@cubic.tron` en Minecraft) está montado en el timeline con opacidad discreta (`~25–35 %`) y en **zona segura interior** (fuera de los bordes recortables y de la interfaz de Shorts/Reels/TikTok). No exportar sin ella salvo instrucción explícita del usuario.
- El trabajo termina en el timeline, guardado. No se exporta hasta que el usuario lo pida.
- FilmCraft y EffectCraft se abren con `tools/open-suite.ps1`: abiertas desde el Explorador no aceptan control. No cerrar las ventanas del usuario.
- Claude Code no oye audio ni ve movimiento: mide y lo dice. En Antigravity, Gemini revisa el movimiento del MP4 y cita el segundo exacto; el audio se mide igual con `qa-export.ps1`. El usuario juzga el balance y el ritmo.
