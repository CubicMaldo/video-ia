# Patrones de animación medidos — *(nombre del nicho)*

> **Regla:** antes de fijar estilo o producir en serie, mide **≥ 3 referentes reales** cuadro a cuadro (*spritesheets* + `ffprobe`/`ebur128` + tiempos reales). No te quedes solo con resúmenes en prosa ni copies assets o marcas de terceros. Respeta [`../../_shared/IMPECCABLE-VIDEO-FLOOR.md`](../../_shared/IMPECCABLE-VIDEO-FLOOR.md).

## 1. Referencias medidas (`analysis.csv`)

| Creador / pieza | Duración | FPS | Cortes (`scene > 0.18`) | Loudness | Qué explica su acabado |
| :--- | :-: | :-: | :-: | :-: | :--- |
| *(pendiente)* | | | | | |

## 2. Sistema base v3 del nicho

- **Fuentes (máx. 2, OFL locales en `assets/fonts/`):**
- **Paleta (máx. 3 roles fijos — fondo, texto, 1 acento):**
- **Curvas / cadencia:** *(p. ej. cámara continua al FPS completo; `60 fps` en UI motion; contraste entre *holds* del sujeto y fluidez de cámara si aplica)*
- **Motion verb y objeto firma:** *(en una frase)*
- **Regla de capas:** diferenciar qué vive *integrado en la escena* (perspectiva, luz, blur) vs. qué es *rótulo plano para leer*.

## 3. Catálogo de patrones reutilizables

| ID | Patrón | Duración | Composición / capas | Easing / cadencia | Cue SFX | Referente medido |
| :- | :--- | :--- | :--- | :--- | :--- | :--- |
| `P1` | *(pendiente)* | | | | | |

## 4. Checklist de acabado v3 (antes de pasar a sonido)

- [ ] Referencias medidas (no inventadas) y cero adornos de relleno ajenos al referente/brief
- [ ] Profundidad, luz/textura o assets reales (cero cajas planas sobre fondo liso)
- [ ] Solape *snappy* cruzando cortes donde aporte ritmo y `0` congelados accidentales > `0.8 s`
- [ ] Interacción/física real (sin discos planos ni saltos de cámara o eje)
- [ ] Contraste `≥ 4.5:1` / `3:1`, piso tipográfico `≥ 28 px` en `1080` corto, `tabular-nums`
- [ ] Licencias verificadas (`sources.txt`) y hechos en `facts.md`
