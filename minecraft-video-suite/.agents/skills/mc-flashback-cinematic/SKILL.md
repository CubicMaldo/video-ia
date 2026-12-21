---
name: mc-flashback-cinematic
description: >-
  Técnicas de rodaje en la instancia real de Minecraft con Flashback (block overrides,
  ocultación de entidades, dirección de mirada de mobs, skins en post, aspect ratios,
  múltiples escenas + export queue y audio en timeline), adaptadas para grabación autónoma
  con mc-explainer / Scene Engine. Referencia base: "How to Make Movies in Minecraft" (Laynce).
---

# `mc-flashback-cinematic` — Rodaje Autónomo en Minecraft Real con Flashback

Skill de **Minecraft Video Suite** basado en el tutorial ***"How to Make Movies in Minecraft"*** de **Laynce** ([YouTube](https://www.youtube.com/watch?v=ZTS-XN7Z3ks)), enfocado en aplicar sus trucos de **Flashback** al flujo de **grabación autónoma en la instancia real de Minecraft** (principalmente junto a `mc-explainer` / Scene Engine).

> **Alcance:** El video original muestra controles manuales dentro del mod Flashback. Esta skill documenta esas técnicas exactas y traduce cada una a cómo aprovecharlas (o automatizarlas) al filmar en la instancia real de Minecraft.

## Por qué Flashback (y no Replay Mod)

- Replay Mod queda limitado para producción moderna (solo tendría sentido si un proyecto obliga a usar Forge).
- **Flashback** ofrece:
  - *Scrubbing* prácticamente instantáneo en el timeline.
  - Copiar y pegar keyframes **incluso entre distintos replays**.
  - Múltiples escenas independientes dentro de una misma grabación.
  - **Export Queue** (renderizado en lote de todas las tomas).
  - *Block overrides* con keyframes, ocultación de entidades, cambio de skin en post, *aspect ratios* nativos e importación de audio en el timeline.

## Flujo de grabación autónoma en la instancia real

1. **Audio primero (`AGENTS.md` §4):** Prepara y limpia la pista de voz antes de filmar. Sus marcas de tiempo guían los *in/out*, el ritmo de cámara y la actuación.
2. **Escena reproducible (`mc-explainer`):** Define el escenario, los actores, las acciones y las cámaras en el plan JSON (`plans/<escena>.json`), o prepara el set en la instancia real.
3. **Preview rápido antes de exportar:**
   - En `mc-explainer`: `python engine/tools/scene.py run plans/<escena>.json --preview` (baja resolución, sin shaders, *contact sheet* por cámara).
   - Valida que ningún bloque, árbol ni espalda tape al sujeto antes de exportar en alta calidad.
4. **Una grabación, múltiples cámaras (batch export):**
   - Captura la acción real una sola vez y genera todas las tomas desde el mismo replay (export en lote con `--export` o *Export Queue* de Flashback).

---

> **Cadencia variable:** una captura no permite cambiar la cadencia de un solo personaje. Filma a velocidad nativa y lleva los momentos expresivos a Blender o a sprites ([cadencia-variable.md](../../../references/cadencia-variable.md), sección 6).

## Técnicas clave del video (manual → autónomo)

### 1. Block Override (quitar o aparecer bloques con keyframes)

- **Qué hace el video (Flashback manual):**
  - Si un bloque estorba en el plano (una roca frente al sujeto o arena donde quedó incrustada la cámara), presiona **`F3 + F4`** para cambiar de espectador a **creativo**, rompe los bloques que obstruyen y vuelve a **`F3 + F4`** (espectador).
  - Flashback crea automáticamente un **keyframe** en el timeline: antes de ese punto los bloques siguen ahí; después desaparecen. Mueve el keyframe justo antes de que empiece la cámara para tener la toma despejada.
- **Cómo aplicarlo en grabación autónoma:**
  - En captura automatizada, prefiere limpiar obstáculos en `setup` o con `events` (`/setblock`, `/fill`) dentro del plan para que la toma salga limpia desde el primer frame.
  - Reserva el *block override* en post cuando una grabación **ya hecha** en la instancia real tenga un bloque accidental en medio del tiro de cámara, o para ocultar soportes/guías temporales usados durante la actuación (ver técnica 3).

### 2. Ocultar entidades en post (*Hide during export*)

- **Qué hace el video (Flashback manual):**
  - Clic derecho sobre una entidad o jugador en Flashback → **`hide during export`**.
  - **Director invisible:** Encoger al jugador con un comando `attribute` (para hacerlo diminuto durante la grabación) y luego ocultarlo en el export.
- **Cómo aplicarlo en grabación autónoma:**
  - Permite meter un **actor guía / trigger humano** en la instancia real para activar físicas, puertas o la atención de mobs sin contaminar el render final.
  - Al finalizar la captura, márcalo oculto al exportar para conservar las reacciones reales del mundo sin mostrar al operador.

### 3. Dirección de mirada de mobs (hostiles y pasivos)

- **Qué hace el video (Flashback manual):**
  - Aprovecha la mecánica vanilla por la que tanto mobs **hostiles** como **pasivos** siguen con la mirada al jugador.
  - **Ejemplo del video (pillager girando la cabeza):**
    1. Colocar una estructura/rampa temporal (en el video, una pila de nieve) en la trayectoria deseada de la mirada.
    2. Encoger al jugador con `attribute` y moverse por esa estructura mientras el mob lo sigue con la cabeza.
    3. En Flashback, ocultar al jugador (`hide during export`) y eliminar la nieve temporal con **block override**.
    4. Resultado: el mob gira la cabeza de forma natural "solo".
- **Cómo aplicarlo en grabación autónoma:**
  - Es el patrón recomendado cuando se necesita una **mirada/reacción orgánica de mob** en el mundo real en lugar de rotaciones artificiales.
  - Si lo automatizas en un plan de escena: usa un actor secundario invisible/ocultable en export + bloques guía fáciles de remover + evento sincronizado por tick o `after`.

### 4. Aspect Ratios cinematográficos y *Cinema Bars*

- **Qué hace el video (Flashback manual):**
  - Dos palancas rápidas para look cinematográfico: **shaders** + relación de aspecto.
  - Panel derecho de Flashback → **`change aspect ratio`**. Presets mencionados:
    - `2.4:1` (panorámico extra ancho)
    - `9:16` (vertical / Shorts)
    - `1:1` (cuadrado)
    - `4:3` y `3:2` (look editorial/cinematográfico; referencia citada en el video: *White Pine*)
  - **Exportar con barras negras / recorte:** En `Export Video` → `Resolution`, reducir el alto respecto al estándar del proyecto. Ejemplo del video en 1440p: de `2560×1440` a `2560×1240` (recorta `100 px` arriba y abajo).
- **Cómo aplicarlo en grabación autónoma:**
  - Alinea el aspect ratio desde la configuración de export con el destino del proyecto: `1920×1080` (`16:9`) horizontal, `1080×1920` (`9:16`) para Shorts, o alto recortado para secuencias tipo cine (`2.4:1`).

### 5. Cambio de skins en post (sin reiniciar el juego)

- **Qué hace el video (Flashback manual):**
  - Antes (Replay Mod) había que cerrar Minecraft, cambiar skin, relanzar y enmascarar pases por cada personaje.
  - En Flashback: **clic derecho sobre el personaje → `upload skin from file` → seleccionar PNG**. Dos clics, sin reexportar múltiples capas.
- **Cómo aplicarlo en grabación autónoma:**
  - Define skins base desde el inicio con `"looks"` / `"people"` en `mc-explainer`.
  - Si necesitas probar un vestuario alternativo o personaje extra sobre una toma ya grabada en la instancia real, reemplaza la skin en Flashback antes del export en vez de repetir la grabación.

### 6. Múltiples escenas + Export Queue (batch rendering)

- **Qué hace el video (Flashback manual):**
  - Esquina inferior de Flashback (flecha abajo) → crear **nuevas escenas** dentro de la misma grabación.
  - Cada escena guarda su propio **timeline, FOV, keyframes de cámara y *block overrides***. Permite corregir cualquier plano individual sin afectar los demás.
  - Con **`I`** y **`O`** se marcan *in* y *out*; en `File > Export Video` se configuran opciones, se nombra la toma (ej. `over the shoulder shot`) y se pulsa **`Add to Queue`**.
  - En `File > Export Queue` → **`Start All`** para renderizar todas las tomas de una sola vez.
- **Cómo aplicarlo en grabación autónoma:**
  - Modela **1 escena grabada = N ángulos/cámaras exportadas en lote**:
    - En `mc-explainer`, agrupa todas las cámaras (`frame`, `keys`, `pov`) que compartan la misma acción dentro del mismo plan JSON y expórtalas en batch (`--export`).
    - En Flashback manual sobre la instancia real, usa una escena por tiro de cámara y deja todo en `Export Queue` antes de renderizar (ahorra supervisión y permite iterar solo el plano que falle).

### 7. Audio directo en el timeline de Flashback

- **Qué hace el video (Flashback manual):**
  - Barra inferior de Flashback → añadir nuevo elemento → **`add audio track`** → botón de keyframe → seleccionar el clip de audio ya grabado/editado.
- **Cómo aplicarlo en grabación autónoma:**
  - Útil cuando se graban diálogos o narración antes de definir el encuadre final en la instancia real: carga la voz limpia en Flashback para clavar los keyframes de cámara y puntos `I`/`O` al ritmo real de las palabras antes de pasar los clips a FilmCraft.

### 8. Actores añadidos en post (addon *Flashback Actors*)

- **Qué es:** [Flashback Actors](https://modrinth.com/mod/flashback-actors), addon no oficial de Fabric (client-side, requiere Flashback) para grabar y animar actores, componer escenas y añadir efectos dentro del replay. Tiene *mob acting*, *director mode*, animación con keyframes (incluida cámara) y skins con parpadeo.
- **Cuándo usarlo:** para sumar personajes, multitudes o actuación a una toma ya grabada sin repetirla. Lo que se captura en vivo sigue siendo cosa de `mc-explainer`.
- **Límites:** los actores solo existen dentro del replay; se guardan en archivos *sidecar* sin tocar el original; el replay debe ser de la misma versión de Minecraft. Se opera a mano en la GUI: el Scene Engine no lo controla.
- **Compatibilidad:** hay build para 26.3 (`0.11.6`), la versión de la instancia `mc-explainer-film`. Instalado en `mc-explainer-film`, aún sin probar en juego. Los replays del Scene Engine quedan en `engine/run/flashback/replays`: cópialos a `minecraft/flashback/replays` de la instancia para editarlos ahí. Es reciente, de código cerrado (ARR) y descarga modelos de Hugging Face para sus subtítulos automáticos.

---

## Checklist rápido antes de exportar una grabación real

- [ ] No hay bloques, vegetación ni paredes cruzando la cámara (revisado en preview o limpiado con *block override*).
- [ ] Cualquier jugador/actor guía y bloque temporal usado para dirigir la mirada de mobs está oculto (`hide during export` + *block override*).
- [ ] Skins definitivas asignadas (`looks`/`people` o `upload skin from file`).
- [ ] Aspect ratio y resolución coinciden con el entregable (`16:9`, `9:16` o recortado panorámico).
- [ ] Todos los ángulos están en escenas separadas / cola de export (*Export Queue* o `cameras` del plan).
- [ ] El video exportado pasa por `tools/qa-export.ps1` y revisión de fluidez antes del montaje final.

## Referencias

- Video fuente: [How to Make Movies in Minecraft — Laynce](https://www.youtube.com/watch?v=ZTS-XN7Z3ks)
- Skill complementaria de automatización completa: [`.agents/skills/mc-explainer/SKILL.md`](../mc-explainer/SKILL.md)
- Flujo 3D alternativo (Blender): [`.agents/skills/mc-blender-cinematic/SKILL.md`](../mc-blender-cinematic/SKILL.md)
