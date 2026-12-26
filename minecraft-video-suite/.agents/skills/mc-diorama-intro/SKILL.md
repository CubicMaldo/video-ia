---
name: mc-diorama-intro
description: >-
  Produce intros y segmentos explicativos de Minecraft en formato diorama 2.5D
  (escenario 3D en corte lateral con construcción bloque por bloque + capa 2D
  de sprites y motion graphics en HyperFrames), inspirado en las intros de
  Cri2Green (EliteCraft 4). Úsalo cuando un episodio o hook necesite explicar
  una economía, mecánica, historia o estructura de forma esquemática y visual,
  combinando mc-explainer o Blender con HyperFrames y FilmCraft.
---

# `mc-diorama-intro` — Dioramas 2.5D + Motion Graphics 2D

Skill especializado de **Minecraft Video Suite** para crear intros o bloques explicativos de 10–30 s en formato **diorama lateral 2.5D**: un corte transversal de terreno y estructuras de Minecraft en 3D plano, potenciado con sprites 2D animados en **HyperFrames (HTML+GSAP)** y rematado en **FilmCraft**.

## 1. Referencia visual obligatoria (regla anti-slop)

Ningún agente debe arrancar este skill sin tener capturas reales guardadas en `references/diorama-cri2green/`.

- **Video de referencia principal:** *Esta es mi TIENDA en EliteCraft 4* — Cri2Green
- **URL:** `https://www.youtube.com/watch?v=wHOubgfiOOA`
- **Segmento objetivo:** `00:00` a `00:18` (18 segundos)

### Desglose plano a plano de la referencia (`00:00`–`00:18`)

| Tiempo | Capa 3D (escenario) | Capa 2D / Motion Graphics | Audio / Ritmo |
| :--- | :--- | :--- | :--- |
| `00:00–00:01` | Corte lateral de suelo (tierra al frente, césped con perspectiva hacia atrás), cielo azul degradado, nubes cuadradas y viñeta oscura suave. | Logo de piedra (*EliteCraft 4*) flotando al centro con balanceo leve. | Voz arranca en frame 1 sin pausa. |
| `00:02–00:04` | Mismo plano general fijo. | Fuente/lluvia de sprites 2D (diamantes, esmeraldas, lingotes de oro e hierro) que salen detrás del logo con gravedad y rebotan al caer al césped. | SFX tipo *pop* / *drop* en cascada. |
| `00:05–00:06` | El logo desaparece; se construyen puestos/tiendas bloque por bloque (troncos, tablones, toldos de lana roja/blanca y rosa/morada) con entrada elástica. | Skins de los jugadores aparecen dentro de cada puesto. | Sonidos de colocación de bloques (`block.wood.place`) + *pops*. |
| `00:07` | Corte seco. | Inserto de meme a pantalla completa (~15–20 frames) sincronizado con el remate verbal. | Golpe cómico / corte abrupto de música. |
| `00:08–00:10` | Zoom suave y paneo hacia el puesto 1 (pólvora). | Ítems (pólvora, TNT 3D escalando, carga ígnea, cohete) aparecen con animación *pop* alrededor del personaje. | *Whoosh* en el paneo + *pop* por ítem. |
| `00:11–00:13` | Paneo lateral al puesto 2 (tintes). | Arco radial de 16 sprites 2D de tintes que entra en cascada sobre el puesto. | Cascada rápida de *pops* con pitch ascendente. |
| `00:14–00:15` | Paneo hacia parcela vacía + corte seco a meme (`00:15`). | Inserto de meme a pantalla completa (~15 frames). | *Whoosh* + efecto cómico. |
| `00:16–00:17` | Puesto 3 construyéndose alrededor de la skin (con brazo curvo sosteniendo tablones). **Detalle clave:** siluetas blancas punteadas aparecen brevemente antes de cada bloque. | Viñeta mantenida; transición limpia al gameplay real en `00:18`. | Ráfaga rápida de `block.place` + *riser* hacia el gameplay. |

### Descarga de frames de referencia (Windows / PowerShell)

Si la carpeta `references/diorama-cri2green/` está vacía, ejecuta una sola vez antes de diseñar:

```powershell
$refDir = "references/diorama-cri2green"
New-Item -ItemType Directory -Force -Path $refDir | Out-Null

# Descarga solo los primeros 19 segundos del video de referencia
yt-dlp --download-sections "*00:00:00-00:00:19" -f "bv*[height<=720][ext=mp4]/b[ext=mp4]" `
  -o "$refDir/ref_cri2green_intro.mp4" "https://www.youtube.com/watch?v=wHOubgfiOOA"

# Extrae 1 frame por segundo y genera contact sheet para inspección rápida
ffmpeg -y -i "$refDir/ref_cri2green_intro.mp4" -vf "fps=1" "$refDir/frame_%02d.png"
ffmpeg -y -i "$refDir/ref_cri2green_intro.mp4" -vf "fps=1,scale=480:-1,tile=5x4" "$refDir/contact_sheet.png"
```

> **Nota sobre la referencia:** en el segundo `00:10` del video original se coló un cursor de mouse sobre el toldo rojo/blanco. Nunca grabes pantalla del viewport; renderiza siempre limpio desde Blender, Flashback o HyperFrames.

## 2. Regla de decisión: ¿`mc-explainer` o Blender?

Elige el backend de captura 3D según lo que pida el guion (pueden mezclarse en un mismo episodio):

| Criterio | Usar `mc-explainer` (Minecraft + Flashback) | Usar Blender (`mcp-for-blender` + MCprep) |
| :--- | :--- | :--- |
| **Velocidad de iteración** | Alta (escenas por JSON y `/setblock`). | Media/baja (requiere iluminar y renderizar). |
| **Construcción de bloques** | `/setblock` secuencial con partículas y sonido real del juego. | Geometry Nodes o *Build Modifier* con escala elástica (`0 → 1.12 → 1`). |
| **Guías punteadas previas (`0:16`)** | Difícil de lograr limpio en vanilla. | Trivial: cubo *wireframe* blanco punteado 2–4 frames antes de cada bloque. |
| **Personajes / Skins** | Jugadores estáticos o acciones vanilla. | Obligatorio si necesitas actuación/siluetas expresivas usando **`Simple Rig`** plano estilo tráiler (cara solo 2D en textura con `face()`; nunca `FancyFeet` ni `player_3d.png`). |
| **Iluminación** | Shaders (Complementary Reimagined) o cielo vanilla. | Control total de *ambient occlusion*, cielo degradado limpio y render con alpha. |

## 3. Especificación técnica por capa

### Capa 1 — Escenario Diorama 2.5D (3D)
- **Composición en corte transversal:** Crea una franja de terreno de 2–3 bloques de profundidad (tierra en la cara frontal, césped arriba) y coloca las estructuras alineadas en un eje horizontal (`X`) para permitir paneos laterales limpios.
- **Cámara diorama (crucial):** Cámara frontal a altura de ojos con **FOV bajo (25°–35°)** (en Blender: lente de `65–85 mm`). Esto aplana la perspectiva para que parezca un diorama 2.5D sin perder profundidad real en los interiores.
- **FPS de captura/render:** Exporta a **60 fps** si habrá *speed-ramps* en FilmCraft (evita depender de *optical flow*).
- **Fondo:** Cielo azul limpio con nubes cuadradas en paralaje lento, o bien render con canal alpha (PNG sequence / ProRes 4444 / WebM alpha) para controlar cielo y viñeta desde HyperFrames.

### Capa 2 — Motion Graphics 2D (`HyperFrames` — HTML+GSAP)
Usa obligatoriamente los tokens del sistema **v2 — Minecraft Native Motion** (salvo que el brief indique explícitamente `style_pack: tactical-clean`):
- **Sprites y texturas:** Siempre reescalados con `image-rendering: pixelated;` (nearest-neighbor). Prohibido el difuminado bilineal, gradientes violetas, glow neón y fuentes Inter/Geist.
- **Tipografía:** `Minecrafter` (`Minecrafter-MA3Dw.ttf`) para títulos/números grandes (≥ 64 px) con sombra dura (`4px 4px 0 #000` o superior según escala), `Minecraft` (`MinecraftBold` / `MinecraftRegular`) para etiquetas, subtítulos y métricas del juego, y `JetBrains Mono` para cifras tabulares o datos técnicos (evita `Silkscreen`/`VT323`, ya retiradas).
- **4 componentes reutilizables a mantener en HyperFrames:**
  1. `item-fountain`: Emite 10–18 sprites PNG de Minecraft desde un punto central con física determinista (`y = y0 + vy*t + 0.5*g*t²`) y rebote amortiguado en la línea del suelo (`y = groundY`).
  2. `item-pop`: Aparición individual de ítems sobre una estructura con curva `back.out(1.7)` (`scale: 0 → 1`) y leve rotación (`-8° → 0°`).
  3. `item-arc`: Distribuye `N` sprites en un semicírculo (`x = cx + r*cos(θ)`, `y = cy - r*sin(θ)`) entrando en cascada con `stagger: 0.04s`.
  4. `vignette-and-cutaway`: Viñeta radial sutil (`rgba(0,0,0,0.35)` en bordes) + soporte para cortes secos de memes de 12–24 frames sin transición.

- **Cadencia:** skins y sprites protagonistas siguen [cadencia-variable.md](../../../references/cadencia-variable.md); paneos, texto y viñeta van en todos los fotogramas.

### Capa 3 — Montaje y Audio (`FilmCraft` + `_shared/`)
- **Audio primero:** Genera la voz (`faster-whisper` / `kokoro-onnx` / `piper`) y extrae timestamps con `transcribe.ps1` **antes** de animar; los timestamps dictan en qué frame entra cada bloque, cada ítem y cada paneo.
- **SFX obligatorios (libres de Content ID):** Usa `sfx-find` y `sfx-cues` (`cues.json` + `credits.txt`) con Kenney CC0, Sonniss GDC o `earshot` para colocar:
  - `block.place` en cada bloque o ráfaga de construcción,
  - `pop` con leve variación de pitch (`+2%` por paso) en los arcos y lluvias de ítems,
  - `whoosh` corto en cada paneo o zoom entre estructuras.
- **Master y QA:** Ejecuta `master-audio.ps1` (`-14 LUFS`, true peak `≤ -1,5 dBTP`) y `qa-export.ps1`.

## 4. Flujo de ejecución (una etapa por prompt)

1. **Gate de referencias:** Verifica que existan frames en `references/diorama-cri2green/` (si no, corre el bloque PowerShell de la Sección 1).
2. **Brief y tabla de beats:** Define en `brief.md` el campo `lane: diorama` (o `hybrid`), `style_pack: v2-pixel`, y la tabla `Tiempo | Voz | Capa 3D (mc-explainer/Blender) | Capa 2D (HyperFrames) | SFX`.
3. **Audio y timestamps:** Graba/genera la voz y corre `transcribe.ps1` para fijar los segundos exactos de cada beat.
4. **Backup + Producción en paralelo:**
   - Corre `backup-scene.ps1` antes de tocar cualquier `.blend` o escena.
   - Genera los planos 3D en `mc-explainer` o Blender (`mcp-for-blender`).
   - Genera las capas 2D transparentes en `HyperFrames`.
5. **Montaje en FilmCraft:** Alinea 3D + 2D + insertos de memes + `sfx-cues`, y exporta.
6. **QA y revisión de movimiento:** Corre `qa-export.ps1` y revisa 1–2 frames clave por plano para ahorrar tokens; delega la revisión del video completo en movimiento a Gemini (`video-jury`).

## 5. Checklist de QA específico (`mc-diorama-intro`)

- [ ] Referencias locales guardadas en `references/diorama-cri2green/`.
- [ ] Todos los sprites 2D mantienen píxeles nítidos (`nearest-neighbor`, sin blur).
- [ ] Cámara 3D con perspectiva aplanada (FOV 25°–35°), sin distorsión gran angular.
- [ ] Cero artefactos de captura (sin cursor de mouse, sin HUD no deseado, sin frames congelados).
- [ ] Cada aparición de bloque, ítem y paneo tiene su SFX sincronizado en `cues.json` con licencia segura registrada en `credits.txt`.
- [ ] `qa-export.ps1` en **PASS** (`-14 LUFS ± 0.5`, true peak `≤ -1,5 dBTP`).
