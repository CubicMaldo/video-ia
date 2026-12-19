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
