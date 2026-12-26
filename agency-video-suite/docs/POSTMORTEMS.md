# Postmortems — Errores que ya pasaron (Agency Video Suite)

Registro histórico de [docs/WORKFLOW.md](WORKFLOW.md). **No es lectura de rutina en producción**; se consulta al auditar regresiones o ampliar `hf-check.mjs` / `motion-kit`.

| Qué pasó | Qué lo evita ahora |
| :--- | :--- |
| **`test-01` y primer `candela-promo`:** escenas armadas improvisando HTML plano de 30–57 líneas porque no existía librería de movimiento | `motion-kit.css` + `motion-kit.js` (`window.AM`) copiados por `new-episode.ps1`, catálogo en `PIEZAS.md` y recetas en `agency-animation-patterns.md` |
| **`candela-promo` borrador (`2026-12-23`):** `30 fps` y cortes secos se sintieron por debajo de `@bezier_lab`/`@eth.motion`/`@itswylvo` | `60 fps` por defecto (`suite.json`) + `AM.cameraWhip`, `AM.matchCut`, `AM.arcTravel` y `.am-device` 3D |
| **`candela-promo` borrador:** `freezedetect` marcó `15.27–16.50 s` (`1.23 s`) congelado en «Tu check-in dura 4 horas.» | `AM.breathe` / `AM.cameraMove` / progreso vivo obligatorio en todo hold `> 0.8 s` (`qa-export.ps1` + `tempo.py`) |
| **`candela-promo` borrador:** disco blanco plano como dedo en `Voy` / `Estoy aquí` / `Ya me fui` y beat de `1 s` demasiado corto en `00:13` | `.am-cursor` + `AM.cursorArc` con trayectoria curva, presión y onda; mínimo `1.6–2.0 s` por acción clave |
| **`candela-promo` etapa 1:** `seed_photos/sources.txt` prohibía publicar las fotos y `city_night.png` estaba a `5.9 km` del corredor real | Gate obligatorio en etapa 1: auditar licencias y coordenadas antes de diseñar |
| **`test-01` / `candela-promo` inicial:** `agency-style-sales` tenía tokens en `PENDIENTE` | Tokens base documentados en `agency-style-sales` + `agency-animation-patterns.md` §2 (override por cliente en `.k`) |
| **`candela-promo` (primer test vertical):** `hf-check.mjs` detectó texto `< 28 px`, `line_unread` en el cierre y `ck-ripple` asomando fuera del card | Revisar siempre `hf-check.mjs` antes de renderizar y usar `.am-mask` / `overflow: hidden` en contenedores de ondas |
| **Antigravity (`session-start-hook.ps1` y `check-env.ps1`):** reportaban `0` referencias visuales (faltaba `-Recurse`) y escondían ArtCraft como piloto | Ambos scripts buscan recursivo en `references/`, reconocen EffectCraft/FilmCraft como primera clase y `CLAUDE.md` → `@AGENTS.md` iguala la entrada con Claude Code |
