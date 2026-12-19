---
name: video-repurpose-clips
description: Convierte un video largo en 3-7 clips cortos (Shorts/Reels/TikTok) sin backend externo: usa transcribe.ps1 para timestamps, puntúa tramos (hook, engagement, value, shareability), escribe clips.json y corta con cut-clips.ps1. Universal para Minecraft y Agency/SaaS.
---

# Repurpose: Video Largo → 3–7 Clips Cortos

Reemplaza el backend de selección/corte tipo SupoClip usando tu propia sesión (**Claude Code o Antigravity**) + herramientas locales (`transcribe.ps1` + `cut-clips.ps1`). Cero Docker, cero APIs extra y sin código de terceros con licencias restrictivas.

## Flujo paso a paso

1. **Transcribir con timestamps (local):**
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\transcribe.ps1 -AudioPath <video_o_audio_largo> -Out episodes/<ep>/edit/transcript.json
   ```
2. **Seleccionar y puntuar 3–7 clips autocontenidos (20–60 s):**
   - Lee `transcript.json` y elige tramos que se entiendan **por sí solos** sin haber visto el inicio del video.
   - **Ajusta `startSec` y `endSec` a límites de frase** (deja ~0.1–0.2 s de margen para no morder consonantes).
   - Puntúa cada clip del `1` al `10` en **4 ejes**:
     - `hook` (frena el scroll en los primeros 2–3 s)
     - `engagement` (tensión, ritmo o emoción sostenida)
     - `value` (dato útil, sorpresa o prueba concreta)
     - `shareability` (ganas de enviarlo o comentarlo)
   - Ordena por puntaje total (`score`) descendente.
   - Escribe un **`hookTitle` de 3–5 palabras** listo para quemar arriba durante los primeros 2–3 s (que funcione sin sonido).
3. **Guardar `episodes/<ep>/clips.json`:**
   ```json
   [
     {
       "id": "clip-01",
       "title": "Nombre descriptivo corto",
       "hookTitle": "TEXTO CORTO ARRIBA",
       "startSec": 42.3,
       "endSec": 84.8,
       "scores": { "hook": 9, "engagement": 8, "value": 8, "shareability": 7 },
       "total": 32,
       "reason": "Por qué funciona solo y dónde está el payoff."
     }
   ]
   ```
4. **Cortar automáticamente con `ffmpeg`:**
   - Horizontal (16:9 original):
     ```powershell
     powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\cut-clips.ps1 -VideoPath <video_largo.mp4> -ClipsJson episodes/<ep>/clips.json
     ```
   - Vertical (9:16 centrado para Shorts/Reels/TikTok):
     ```powershell
     powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\cut-clips.ps1 -VideoPath <video_largo.mp4> -ClipsJson episodes/<ep>/clips.json -Vertical
     ```
5. **Acabado y QA:**
   - Abre los clips exportados en `episodes/<ep>/exports/clips/` dentro de **FilmCraft** (o **HyperFrames** para captions/hook title animados) respetando las **2 fuentes + 3 colores** del canal.
   - Corre `tools/qa-export.ps1` y revisa con `video-jury`.
   - Al publicar, registra resultados en `episodes/retention-tracker.csv` (`script-track`).
