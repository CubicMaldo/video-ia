---
name: mc-blender-cinematic
description: Flujo de escenas 3D de Minecraft en Blender 4.5 vía MCP (mcp-for-blender). Activar al construir entornos voxel, iluminar tomas, animar cámaras/rigs o renderizar clips e imágenes para FilmCraft o EffectCraft.
---

# Cinemáticas 3D de Minecraft en Blender 4.5

## Pre-requisitos antes de editar

1. Verificar que el servidor MCP `blender` responda (addon `MCP for Blender` activo en `View3D > Sidebar > MCP for Blender`).
2. Si existe un `.blend` previo en `episodes/<ep>/blender/`, hacer backup antes de cambios grandes:
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\backup-scene.ps1 -Path <archivo.blend>
   ```
3. Confirmar si `Mineways` y `MCPrep` están instalados (`tools/check-env.ps1`). Nunca inventar mallas Minecraft mediante "texto a 3D".

## Estética objetivo (estilo tráiler de Minecraft / SpeedSilver)

> **Prioridad de dirección:** personajes de **rig plano sin expresiones faciales** (`Simple Rig`), expresando emoción únicamente mediante **poses y movimiento corporal tipo caricatura**, al estilo de los tráilers oficiales de Minecraft. Evitar rigs realistas con extremidades dobladas, cejas, dientes o caras animadas (p. ej. no usar `Player FancyFeet` para este estilo).

## Flujo recomendado por plano (referencia de tutorial)

1. **Inicio y escena base:**
   - Limpiar objetos iniciales innecesarios antes de importar el entorno real (`Mineways` `.obj` o `.blend` base en `assets/worlds/`).
2. **Estructura y texturas limpias (`Bare Bones`):**
   - Aplicar el paquete de texturas **Bare Bones** descomprimido sobre los bloques del mundo (estilo limpio tipo tráiler). Corregir manualmente o eliminar bloques con bugs de textura.
   - Si no se usa Bare Bones, mantener `MCPrep` con interpolación `Closest` (pixel-art sin blur).
3. **Sol y sombras estilo animación:**
   - En vista renderizada, **reducir el ángulo del sol** para suavizar y aplanar las sombras de forma acorde al estilo animado (evitar sombras excesivamente duras/realistas).
4. **Cielo dinámico y nubes (`Dynamic Sky`):**
   - Activar el add-on nativo **`Dynamic Sky`**, retirar nubes sobrantes y ajustar el cielo a **azul tipo tráiler con horizonte claro**.
   - Orientar la luz con el controlador esférico del sol y, en *Shading* de las nubes, conectar `Principled BSDF` a la salida de superficie para mostrar sus texturas.
5. **Rig plano y personaje (`Simple Rig`):**
   - Priorizar **rigs planos sin expresiones** (`Simple Rig` — evitar doblar extremidades con rigs realistas/faciales).
   - Posicionar con cursor 3D → *Append* de la colección del rig → aplicar skin y revisar balance/tinte para evitar dominancia azul excesiva del cielo sobre la skin.
   - Actuar la emoción con **timing, silueta, anticipación y movimiento corporal** (sin rigs faciales).
   - Terminados los arcos, aplicar la **cadencia por emoción** con el modificador `Stepped` (`C2` por defecto, cámara continua, sin *motion blur*). Función `set_cadence` y tabla de emociones en [cadencia-variable.md](../../../references/cadencia-variable.md).
6. **Configuración de cámara:**
   - Posicionar y bloquear la cámara hacia personaje y escenario priorizando silueta y lectura clara (28–35 mm escala de mundo, 50–85 mm retrato/sujeto).
7. **Compositor y corrección de color:**
   - Activar `Use Nodes` sin desconectar los nodos base y habilitar vista previa en el visor (*Backdrop*).
   - Ajustar **Brightness/Contrast**, **Hue/Saturation** y **`Color Balance`** para equilibrar el tono general del render (referencia de dirección, no receta rígida).
8. **Resplandor controlado (`Glare`):**
   - Añadir nodo **`Glare`** en modo **`Bloom`**, ajustando `Stretch`, tamaño e intensidad para un brillo controlado antes del render final (sin quemar blancos).
9. **Prueba rápida y salida:**
   - Renderizar primero 1–2 frames clave para revisión visual antes de lanzar secuencias largas.
   - Fondo completo → MP4 H.264/ProRes o secuencia PNG en `episodes/<ep>/blender/`.
   - Elementos aislados para **EffectCraft** → PNG RGBA (fondo transparente).
   - Mantener el mismo FPS y resolución del proyecto en FilmCraft (`1920×1080` @ 30/60 fps; Shorts `1080×1920`).
10. **Elegir PC o Colab:**
   - Por defecto, renderiza en la PC (`test-02-mc`: ~2,5 s por frame en EEVEE; sin cortes ni esperas de asignación).
   - Usa Colab (`tools/colab-render.ps1`, ver [COLAB.md](../../docs/COLAB.md)) si la PC debe quedar libre o si el render es largo (horas en local). La L4 renderiza ~2× más rápido por frame, pero el arranque por bloque, las desconexiones y los reintentos quitan gran parte de la ventaja en tiempo total.
   - Coste: un render completo de ~800 frames gasta menos de 1 unidad de las 200 mensuales de Google AI Pro. La unidad no es el límite; el límite es el tiempo y la fiabilidad.
   - Antes de lanzar Colab, confirma con `colab usage` que hay saldo y que no quedan sesiones abiertas.

## Importar mods de Minecraft en Blender

Referencia base: [Cómo usar MODS de Minecraft en Blender SIN COMPLICARTE — SaGa_XQ](https://www.youtube.com/watch?v=kSTJq_069iQ). Cuatro rutas según lo que necesites traer:

1. **Mundos con mods/datapacks (`MiEx` / Minecraft Exporter):**
   - Abre el mundo en `MiEx` (`.jar`); si usas otro launcher (p. ej. CurseForge), apunta a la carpeta del perfil o carga los recursos desde `Tools > Install Resource Pack` seleccionando la carpeta `mods`.
   - Acepta la carga de recursos/texturas de mods y activa el paquete de compatibilidad **`Blender Cycles`** (sin él, el mundo puede aparecer negro o con errores).
   - Selecciona la zona y exporta. En Blender: `File > Import > MiEx` y elige **solo** el archivo principal del mundo (no el de `materials`).
   - **Límite:** `MiEx` está en beta y no soporta todos los mods (en la prueba cargaron *Gravestone* y *Refurbished Furniture*, pero *Create* no).

2. **Mobs y personajes de mods (`.geo.json` + Blockbench → `glTF`):**
   - Descarga el `.jar` del mod (p. ej. *Naturalist* en CurseForge/Modrinth) y extráelo como archivo comprimido.
   - Busca en `assets/<mod>/geo/` los archivos `.geo.json` (si el mod no trae `.geo`, este método no sirve; p. ej. *Alex's Caves* falló en la prueba).
   - Ábrelos en **Blockbench** y arrastra su textura `.png` desde `assets/<mod>/textures/` para aplicarla.
   - Exporta como **`.glTF`** con **`Export Groups as Armature`** activado (conserva huesos y evita riggear de cero) e impórtalo en Blender (`File > Import > glTF`).

3. **Decoraciones y bloques con modelo custom (`models/` + Blockbench → `OBJ`):**
   - Tras extraer el `.jar` (p. ej. *Refurbished Furniture*), entra en `assets/<mod>/models/` (`block`, `item`, etc.).
   - Al abrir el `.json` en Blockbench, si avisa que no tiene modelo/textura base, usa **`Open Parent and Adopt`** para heredar la geometría/textura automáticamente.
   - Exporta como **`.obj`** (con su `.mtl`) e importa en Blender (`File > Import > OBJ`).
   - En cada material del objeto, cambia la interpolación de la textura de `Base Color` de `Linear` a **`Closest`** para mantener el pixel-art nítido.

4. **Bloques e ítems custom (solo textura):**
   - **Bloque custom:** En Blockbench (`Java Block/Item` o `Generic Model`), crea un cubo de `16×16` con *Box/Perfect UV*, genera una textura y pega en sus caras los PNG sacados de `assets/<mod>/textures/` (p. ej. *Biomes O' Plenty*). Exporta como `.obj` e importa en Blender con interpolación `Closest`.
   - **Ítem custom con volumen:** `Add > Image > Mesh Plane` con el PNG del ítem → interpolación **`Closest`** → para darle grosor, extruye manualmente o usa el asset **`Alpha Face Deleter`** del addon **MiBlend** (con *Auto Detect Subdivisions*).

## Referencias

- Tutorial de mods a Blender: [Cómo usar MODS de Minecraft en Blender SIN COMPLICARTE — SaGa_XQ](https://www.youtube.com/watch?v=kSTJq_069iQ)
  - Relacionado: [Cómo usar MiExporter](https://youtu.be/P-BG2ctMoVI)
