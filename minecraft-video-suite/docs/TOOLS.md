# Inventario de Herramientas y Estado Real

Verificado en esta máquina el **2026-12-18**.

## 1. Instaladas y verificadas

| Herramienta | Rol | Ruta / Comando verificado | MCP |
| :--- | :--- | :--- | :--- |
| **Blender 4.5.18** | Escenas 3D, iluminación, niebla, cámaras y render | `C:\Users\Maldonado\AppData\Local\Programs\Blender Foundation\blender-4.5.18-windows-x64\blender.exe` | `uvx mcp-for-blender` |
| **Addon `blender_mcp.py` v2.0** | Puente socket dentro de Blender 4.5 | `%APPDATA%\Blender Foundation\Blender\4.5\scripts\addons\blender_mcp.py` (`View3D > Sidebar > MCP for Blender`) | Requerido por `mcp-for-blender` |
| **ArtCraft EffectCraft** | Motion graphics, HUDs, tipografía cinética, compositing | `C:\Program Files\ArtCraft\EffectCraft\effectcraft-cli.exe` | `mcp` y `mcp --bridge 9877` |
| **ArtCraft FigCraft** | Layouts estáticos, mapas base, plates de HUD y miniaturas | `C:\Program Files\ArtCraft\FigCraft\figcraft-cli.exe` | `mcp` |
| **ArtCraft FilmCraft** | NLE: timeline, cortes, pacing, transiciones, audio | `C:\Program Files\ArtCraft\FilmCraft\filmcraft-cli.exe` | `mcp` |
| **FFmpeg 9.0.1 / FFprobe 9.0.1** | QA post-export, loudness, silencios, contact sheets, conversión | `ffmpeg` / `ffprobe` en `PATH` | CLI (usado por `tools/qa-export.ps1`) |
| **uv / uvx** | Lanzador de `mcp-for-blender` y CLIs Python | `uv` / `uvx` en `PATH` | — |
| **Node.js / Git** | Utilidades generales y control de versiones | `node` / `git` en `PATH` | — |

## 2. MCPs en modo GUI en vivo y aislados a este proyecto

Ambos harnesses quedan **totalmente limpios** fuera de esta carpeta (verificado: ni `~/.gemini/config/mcp_config.json` ni `mcpServers` global de `~/.claude.json` contienen Blender ni ArtCraft). Los **4 servidores** están configurados para **controlar las GUIs abiertas en vivo** (eliminamos el `effectcraft` headless duplicado para ahorrar tokens):

| MCP | Comando / Modo en vivo | Requisito al abrir |
| :--- | :--- | :--- |
| **`blender`** | `uvx mcp-for-blender` | Abrir Blender 4.5 → `View3D > Sidebar > MCP for Blender` → conectar |
| **`effectcraft`** | `effectcraft-cli.exe mcp --bridge 9877` | Abrir EffectCraft con `effectcraft.exe --control 9877` (`open-suite.ps1` ya lo hace) |
| **`figcraft`** | `figcraft-cli.exe mcp --attach 9879` (app abierta con `figcraft --control 9879 --automation-read-root <suite> --automation-write-root <suite>`, lo hace `tools/open-suite.ps1`)` | Permitir agentes en `Preferences > AI agents` **y** que `%APPDATA%\FigCraft\state.json` tenga `prefs.agents.readRoot`/`writeRoot` = `<suite>` (la UI no expone ese campo; vacío = `Documents\ArtCraft\Agents\FigCraft` y el MCP rechaza la ventana). Editar con FigCraft cerrado |
| **`filmcraft`** | `powershell` wrapper que carga `FILMCRAFT_CONTROL_TOKEN` (User) y ejecuta `filmcraft-cli.exe --bridge 127.0.0.1:9878 mcp` | Iniciar con `filmcraft.exe --control 9878` **con el mismo token** (64 hex) en el entorno: usa `open-suite.ps1 -Only FilmCraft`. Abrirlo desde el Explorador deja el bridge apagado |

Token de FilmCraft (una sola vez; el wrapper de `.mcp.json` lo lee del registro, así que no depende del entorno heredado por Claude):
```powershell
$b = New-Object byte[] 32; [Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($b); [Environment]::SetEnvironmentVariable('FILMCRAFT_CONTROL_TOKEN', (-join ($b | ForEach-Object { $_.ToString('x2') })), 'User')
```

Verificación rápida de los 4 bridges (token, puertos 9876/9877/9878 y roots de FigCraft): `tools\check-env.ps1`, sección `Bridge`.

Para lanzar las 4 apps con los puertos correctos (`-Only FilmCraft` relanza una sola):
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\open-suite.ps1
```

- **Claude Code:** lee `.mcp.json` en la raíz (alcance de proyecto; aprueba los servidores al abrir la carpeta; `claude mcp reset-project-choices` si quieres resetear).
- **Antigravity:** lee el plugin de workspace `.agents/plugins/minecraft-video-mcp/` (`isGlobal: false`; `0` fugas sin este workspace).

## 3. Estado de herramientas y assets para Minecraft

| Herramienta / Asset | Para qué sirve | Estado real (`2026-12-18`) |
| :--- | :--- | :--- |
| **MCPrep 3.6.3** (addon Blender) | Arreglar materiales, texturas pixel-art PBR, spawners de mobs/items y skies | **Instalado y activado** en Blender 4.5 (`%APPDATA%\Blender Foundation\Blender\4.5\scripts\addons\MCprep_addon`) |
| **Rigs de personaje Minecraft** | Cinemáticas estilo tráiler (sin expresiones faciales) en `assets/rigs/` | **Listo:** `Simple Rig - Boxscape-TheDuckCow.blend` (colección `Simple Player`, **principal**), `Simple Slim Rig - Boxscape-TheDuckCow.blend` (copiados de `MCprep_resources\rigs\player\`). *(No usar `Player FancyFeet` para estilo tráiler.)* |
| **Bare Bones (texturas tráiler)** | Pack 16× limpio estilo tráiler en `assets/texturepacks/BareBones/` | **Listo:** `Bare Bones 1.4.12` (`1.21–1.21.11`, Modrinth oficial, zip + carpeta descomprimida) |
| **Dynamic Sky (Blender 4.5)** | Cielo dinámico azul tráiler con horizonte claro | **Listo:** `bl_ext.user_default.dynamic_sky` v1.0.6 instalado y activado (`bpy.ops.sky.dyn`) |
| **Fuentes OFL con carácter** | Display + tabular para HUDs en `assets/fonts/` | **Listo:** `BarlowCondensed-Bold.ttf`, `BarlowCondensed-ExtraBold.ttf`, `JetBrainsMono-VF.ttf` |
| **SFX UI (`assets/sfx/ui/`)** | Clicks, snaps, confirms, open/close, glitch | **Listo:** 14 `.wav` CC0 (`Calinou/kenney-interface-sounds`) + `LICENSE_kenney_CC0.txt` |
| **SFX cinemáticos y game cues** | `impacts/`, `whooshes/`, `risers/`, `game-cues/` (ej. kill sound de Apex Legends) | **Carpetas listas;** pendiente agregar tu librería |
| **Transcripción / audio local** | `tools/transcribe.ps1` reutilizando `studio-audio` (`cli.py`: `transcribe`, `cuts`, `bpm`, `audio` con `faster-whisper`/`parakeet`/`kokoro-onnx`/`piper-tts`) | **Listo** (sin duplicar `.venv`) |
| **Handy** | Dictado rápido por voz para guiones/notas (`%LOCALAPPDATA%\Handy\handy.exe`) | **Instalado** (`%APPDATA%\com.pais.handy\models` vacío actualmente) |
| **Junction Claude Code** | Compartir skills sin duplicarlos | **Listo:** `.claude\skills` → `.agents\skills` |
| **Git** | Control de versiones de skills, docs y guiones | **Iniciado** en rama `main` |
| **Mineways** | Exportar chunks/mundos reales de Minecraft Java a `.obj` para Blender | **Instalado:** `C:\Tools\mineways\Mineways.exe` (descomprimido desde `Downloads\mineways.zip`) |
| **Referencias SpeedSilver (`references/`)** | Gate anti-slop para fijar tokens en `mc-style-speedsilver` | **Pendiente** (se agregarán después) |
| **Replay Mod / Fabric** *(solo si grabas gameplay)* | Tomas de cámara cinemática dentro de Minecraft real | Opcional |

## 4. Opciones locales existentes para audio / transcripción (sin copiar venvs)

No duplicamos entornos pesados aquí; si necesitas transcripción con timestamps por palabra o TTS local, ya existen dos referencias previas en tu máquina:
1. **FunAudioLLM** (`SenseVoiceSmall` + `fsmn-vad` + `ct-punc` + `cam++`) — documentado en `MaldoVault` (`05_Knowledge/Transcripcion_Local_FunAudioLLM.md`) y usado en `C:\Users\Maldonado\Videos\Artcraft\engine\transcriber.py`.
2. **Entorno `studio-audio`** (`faster-whisper`, `kokoro-onnx`, `piper-tts`, `transcribe-cpp==0.4.2`) — existe en `C:\Users\Maldonado\Documents\Projects\video-ia\studio-motor-video\workers\audio\.venv`.

> Recomendación: si vas a grabar o generar voz para el episodio piloto, decide primero **una sola** opción de transcripción y úsala por CLI hacia `episodes/<ep>/edit/transcript.json` + `.srt`.

## 5. Plan B opcional

- **DaVinci Resolve (gratis):** no está instalado ni es obligatorio hoy; consíguelo solo si en la prueba piloto `FilmCraft` limita *speed-ramping* con flujo óptico, color grading o mezcla Fairlight.
