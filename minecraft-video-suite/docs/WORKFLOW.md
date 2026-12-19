# Flujo de Producción (MCPs + Skills + Hooks)

Pipeline mínimo por episodio, **audio primero** y con revisión humana en los 2 puntos que más impactan la retención (hook + visual lock).

```text
[1. Brief y Guion]      episodes/<ep>/brief.md + script.md (tabla Visual | Voz | SFX)
        │
        ▼
[2. Audio primero]      Voz limpia (propia o TTS) -> episodes/<ep>/edit/voice.wav
        │               + transcripción con timestamps (.srt / .json)
        ▼
[3. Gate de Referencia] Skill mc-style-speedsilver (requiere capturas reales en references/)
        │
        ├────────────────────────────────────┐
        ▼                                    ▼
[4a. 3D en Blender]                  [4b. Motion Graphics]
  Skill: mc-blender-cinematic          Skill: mc-motion-graphics
  MCP: blender                         MCP: figcraft + effectcraft
  Backup previo -> render clips        Templates HUD, mapas, tipografía
  (MP4 o PNG RGBA) -> blender/         -> motion/
        │                                    │
        └──────────────┬─────────────────────┘
                       ▼
[5. Ensamble y Ritmo]  Skill: mc-pacing-edit
                       MCP: filmcraft
                       Poda dead air, J/L cuts, speed-ramp,
                       música adaptativa + SFX -> exports/final.mp4
                       │
                       ▼
[6. QA Automático]     tools/qa-export.ps1 -VideoPath <final.mp4>
                       ffprobe + LUFS/TP + silencios + negros + contact-sheet.jpg
                       │
                       ▼
[7. Revisión / Jury]   Skill: mc-video-jury
                       Inspección de hook (0-30 s), legibilidad, ritmo y audio
```

## Crear un episodio nuevo

```powershell
Copy-Item -Recurse .\episodes\_template .\episodes\ep01-slug
```

## Reglas para delegar al agente sin perder calidad

- **Una etapa a la vez**, con un resultado revisable por etapa (no pedir "hazme el video de 12 min entero" en un solo prompt).
- **Backup automático antes de escenas críticas:**
  ```powershell
  powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\backup-scene.ps1 -Path .\episodes\ep01-slug\blender\escena01.blend
  ```
- **Primera prueba piloto recomendada:** un clip de **30–45 s** (1 toma 3D en Blender + 2 motion graphics en EffectCraft + voz/SFX/cortes en FilmCraft) para comprobar que el acabado visual de ArtCraft + Blender cumple tu estándar *antes* de producir un episodio completo.
