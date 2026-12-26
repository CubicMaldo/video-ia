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
3. Un episodio no necesita el MCP: `tools/mc_shots.py` construye y renderiza con Blender sin ventana. El MCP sirve para explorar o ajustar una escena abierta.
4. Nunca inventar mallas Minecraft mediante "texto a 3D".

## Estética objetivo (estilo tráiler de Minecraft / SpeedSilver)

> **Prioridad de dirección:** personajes de **rig plano** (`Simple Rig`), expresando emoción sobre todo con **poses y movimiento corporal tipo caricatura**, al estilo de los tráilers oficiales de Minecraft. **Permitido:** expresiones 2D planas en textura con `face()` (`tools/blender/mc_faces.py`): solo ojos y cejas, boca fija, cambio en seco. **Prohibido:** caras, cejas o dientes en malla, `Player FancyFeet` y rigs realistas con extremidades dobladas.

**Look:** los episodios nuevos usan `mc_look` (`K.activa({plano: situación})` antes de `begin`). Luz, niebla, materiales, oclusión ambiental, partículas y color salen de ahí; valores, ajustes y errores en [minecraft-official-trailers-style.md](../../../references/minecraft-official-trailers-style.md). Solo aparece en `lamina-final` y `colab`: `lamina` y `borrador` salen sencillos y rápidos para decidir planos y animación. No pongas a mano otra niebla, otro bloom ni otra viñeta encima.

## Empezar desde lo aprobado

Busca primero en [PIEZAS.md](../../../docs/PIEZAS.md): gestos, cámara, lugares y sonidos que el usuario ya aprobó en `test-1.0-mc`. El episodio solo escribe `blender/shots.py`, a partir de la plantilla, y se construye con `python tools/mc_shots.py episodes/<ep> construir|lamina|borrador|lamina-final|colab|limpio`. Adapta cada pieza a la historia: dos episodios no deben verse iguales.

- **Personajes (`Char`, `rigid`):** cada extremidad y el torso son bloques enteros. Sin codos, rodillas ni cintura. La fuerza de una pose sale del ángulo del brazo o la pierna completos y de la inclinación del cuerpo. Para agacharse o sentarse, la pierna se desplaza entera y puede asomar por delante del pecho.
- **Mobs sin rasgos añadidos:** quita bocas, cejas o párpados que el rig agregue y Minecraft no tenga (el cerdo de MCprep trae una boca bajo el hocico).
- **Aldeanos:** los que no usan las manos llevan los brazos cruzados de Java (`cross_arms`), con la misma textura.
- **Cielo (`world`, `clouds`):** azul intenso arriba y horizonte claro, nubes planas. Con `mc_look`, la niebla empieza a pocos bloques, crece con la distancia y se aclara hacia el sol; sin él queda la bruma `haze`, desde 24 bloques.
- **Bloques que se rompen (`crack`, `chips`):** grietas `destroy_stage` encima y partículas planas. El bloque no cambia de tamaño nunca.
- **Partículas:** texturas del juego o del mod, planas, de cara a la cámara y con el mismo píxel: `K.burst` y las motas de `mc_look`, y `particula` de `mc_particulas` (crear antes la cámara del plano).
- **Objetos en la mano:** comprueba hacia dónde apuntan. Reflejar no es girar 180°: un giro en Y los pone boca abajo.
- **Fuentes de luz:** lo que brilla emite, con núcleo claro, borde de color y halo: `K.emisor` o el ajuste `fuentes`.
- **Cámara (`camera`):** curva suave en todos los cuadros. En un dolly zoom avanza y abre el lente hasta el corte, sin frenar, y el sujeto va en `C1`.
- **Primer término limpio:** en un primer plano, quita a los personajes que compitan con el sujeto y pon pasto u otro relleno del lugar.

`mc_shots.py` pasa la revisión sola. Para una escena hecha a mano, pásala así y corrige los FALLO:

```powershell
& "$env:LOCALAPPDATA\Programs\Blender Foundation\blender-4.5.18-windows-x64\blender.exe" -b <escena.blend> --python-exit-code 1 -P ..\_shared\tools\check_scene.py
```

## Escena a mano (referencia de tutorial)

Solo para una escena suelta fuera de `shots.py`. En un episodio, el terreno, el cielo, la luz y el color ya los ponen `mc_world`, `mc_sift` o `mc_sets` y `mc_episode`.

1. **Inicio y escena base:**
   - Limpiar objetos iniciales innecesarios antes de importar el entorno real (`Mineways` `.obj` o `.blend` base en `assets/worlds/`).
2. **Estructura y texturas limpias (`Bare Bones`):**
   - Aplicar el paquete de texturas **Bare Bones** descomprimido sobre los bloques del mundo (estilo limpio tipo tráiler). Corregir manualmente o eliminar bloques con bugs de textura.
   - Si no se usa Bare Bones, mantener `MCPrep` con interpolación `Closest` (pixel-art sin blur).
3. **Sol y sombras estilo animación:**
   - La sombra de lo que deja pasar la luz multiplica el tiempo de cada cuadro. Líquidos: `use_transparent_shadow = False` en el material (sombra opaca). Copos, motas y destellos: `visible_shadow = False`. `check_scene.py` da AVISO.
   - Sol de lado o en tres cuartos, a unos 50° de la cámara y 36° de alto, nunca de frente. Tamaño angular de 2,5° para una penumbra suave, y relleno de color en la sombra.
4. **Cielo dinámico y nubes (`Dynamic Sky`):**
   - Activar el add-on nativo **`Dynamic Sky`**, retirar nubes sobrantes y ajustar el cielo a **azul tipo tráiler con horizonte claro**.
   - Orientar la luz con el controlador esférico del sol y, en *Shading* de las nubes, conectar `Principled BSDF` a la salida de superficie para mostrar sus texturas.
5. **Rig plano y personaje (`Simple Rig`):**
   - Priorizar **rigs planos** (`Simple Rig` — evitar doblar extremidades con rigs realistas/faciales).
   - Posicionar con cursor 3D → *Append* de la colección del rig → aplicar skin y revisar balance/tinte para evitar dominancia azul excesiva del cielo sobre la skin.
   - Actuar la emoción con **timing, silueta, anticipación y movimiento corporal**; la cara 2D (`face()`) solo la refuerza (sin rigs faciales).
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
   - Mantener el mismo FPS y resolución del proyecto en FilmCraft (Shorts `1080×1920` a 30 fps salvo que el `prompt.md` pida otro; largos `1920×1080` a 30/60).
10. **Elegir PC o Colab:**
   - Lámina y borradores: en la PC, con visuales sencillos. Lámina final: en la PC, con todo el look, al aprobarse el borrador.
   - Render final: en Colab con L4 y en segundo plano mientras se edita (`mc_shots.py colab`, ver [COLAB.md](../../../docs/COLAB.md)), después de una prueba de unos 24 cuadros. En `test-1.0-mc`, 960 cuadros gastaron 1,67 unidades.
   - Un error 503 es falta de máquinas: el script insiste solo durante una hora. Si se rinde, avisar al usuario.
   - El video final sale limpio, sin voz, sonidos ni textos.
   - Antes de lanzar Colab, confirma con `colab usage` que hay saldo y que no quedan sesiones abiertas. Si hay alguna, avisa; no la cierres sin permiso.

## Importar mods de Minecraft en Blender

**En un episodio, primero lo propio:** `mc_world.py` para el terreno con bloques del mod y `mc_mobs.py` para mobs GeckoLib o de clases Java, sin pasar por Blockbench. Un mob nuevo se añade en `modelo()`. Pasos en «Mundos y mods reales» de [WORKFLOW.md](../../../docs/WORKFLOW.md). Lo de abajo es la vía manual, por si algo no carga.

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
