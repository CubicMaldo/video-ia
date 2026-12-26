---
name: video-variants
description: Después de tener el video principal, crea variaciones de edición para Trial Reels de Instagram y variantes de miniatura/título para YouTube, y registra cuál gana. Úsalo al terminar un export, al publicar un Reel o antes de publicar un video largo.
---

# Variantes: un master, varias oportunidades de alcance

El video principal no es el final: es el **master**. De él salen (a) versiones para **Trial Reels** y (b) **miniaturas/títulos** para video largo.

## 1. Trial Reels: datos

**Oficial** ([Instagram for Creators, 10-12-2024](https://creators.instagram.com/blog/instagram-trial-reels)):
- Se muestran primero a **no seguidores**; no salen en el perfil ni en el feed de tus seguidores (pueden verlos por DM o páginas de audio/ubicación/filtro).
- Métricas a las ~24 h. Puedes compartirlo con todos cuando quieras, o activar auto-compartir según las reproducciones de las primeras 72 h.

**Cifras que publica Instagram** (autoinformadas, sin metodología; vía [Social Media Today](https://socialmediatoday.com/news/instagram-trial-reels-increase-reach-tests/750121/)): 40 % de quienes los probaron empezaron a publicar más Reels, y de ese grupo el 80 % ganó alcance entre no seguidores.

**Sin verificar** (blogs; revisa en tu app): requisitos de cuenta (pública, mínimo de seguidores), límite diario y que un trial suele tener menos alcance que un Reel normal. Por eso: **compara trials contra trials**.

**Por qué importan:** prueban hooks sin arriesgar la audiencia actual y cada variante llega a gente nueva.

## 2. Cómo variar la edición

**Paso previo — Diagnóstico del master:** antes de abrir variantes, revisa qué métrica flojea en el original (no saques variaciones al azar):
- ***Skip rate* alto (0–3 s):** varía apertura, primer frame o entra directo al payoff.
- ***Watch time* / `%` visto bajo:** recorta duración, acelera ritmo o prueba versión *micro* en loop.
- ***Saves* / *sends* / comentarios bajos:** refuerza prueba visual, demo sin sonido o cierre/pregunta.

Con el master aprobado por `video-jury`, saca 3–5 variantes. **Una palanca por variante** (si cambias todo, no sabes qué funcionó). Instagram detecta reposts simples (zoom `1.02×`, espejo o cambiar solo una línea): las variantes deben tener **cambio estructural real en los primeros 3 s**:

| Arquetipo / palanca | Qué cambia | Métrica que prueba |
| :-- | :-- | :-- |
| **Straight In** (orden / poda) | Recorta el setup inicial para llegar ~3 s antes al payoff o demo | *Skip rate* |
| **Micro / Pure Demo** (duración) | Solo el corazón visual (~12–15 s) cerrado en loop limpio | *Watch time* + *sends* |
| **Visual Breakdown** (sin sonido) | Freeze inicial + callouts/flechas claras que explican el punto en silencio | *Skip rate* + `%` visto |
| **Opening con movimiento** (primer frame) | Nueva entrada visual/cámara sobre el mismo audio | *Skip rate* |
| **Contraste visual** (tratamiento) | Cambio fuerte de estado visual solo si sirve a la historia (ej. B&N → color en un tema de color) | *Skip rate* + retención |
| **Audio / captions** | Otra música/SFX en el hook o jerarquía de subtítulos | Retención inicial |

- La identidad del canal no cambia: mismas 2 fuentes, 3 colores e `IMPECCABLE-VIDEO-FLOOR.md`.
- Exporta como `exports/<ep>_v2.mp4`, `_v3.mp4`… y pasa cada uno por `tools/qa-export.ps1`.
- **Portada en grilla:** antes de subir, verifica cómo se recorta el frame de portada elegido dentro de la grilla del perfil (`3:4` / `9:16`).
- **Leer ganador sin ruido** *(heurística operativa, no norma oficial de Instagram)*: anota cada variante en `episodes/<ep>/variants.csv`, compara **trials contra trials** a las 24–72 h y no declares ganador por diferencias mínimas — busca **≥ 5 puntos en *skip rate*** o **≥ 1,5× en métricas por 1K vistas** (*saves*, *sends*, *follows*). Empuja la ganadora en ≤ 48 h y lleva la regla aprendida a `script-track`.

## 3. Miniaturas (video largo)

La miniatura es lo primero que se ve: decide el clic y fija la promesa que el hook debe cumplir. **Para video largo, define y aprueba los 3 conceptos (título + boceto de miniatura) *antes* de escribir el guion y grabar** (etapa 2 de `_shared/WORKFLOW.md`); aquí solo se ejecutan, pulen y prueban en A/B.

- **Referencias:** capturas reales del nicho en `references/thumbnails/` (solo locales) y una fila por cada una en `references/thumbnails/refs.csv` (`file,url,views,por_que_funciona`). Sin referencias, pídelas antes de diseñar.
- **Sistema:** 2–3 plantillas reutilizables en `assets/thumbnail-templates/` (FigCraft). Salidas del episodio en `episodes/<ep>/thumbnails/`.
- **Variantes:** 3 **conceptos** distintos (sujeto, emoción, antes/después, objeto en juego), no 3 colores del mismo. Texto de 0–4 palabras que no repita el título. Revisa que se entienda reducida a 320 px de ancho.
- **Checklist visual de miniatura *(evidencia `QteAveC6Eqo`)*:**
  - **1 foco claro + emoción/progresión legible:** prefiere estructuras probadas (`Antes/Después`, comparativa binaria, grilla limpia o escena *hero* sin texto) sobre collages ruidosos.
  - **Sujeto/cara iluminado sobre fondo oscuro:** aunque el tono sea terror o noche, la atmósfera oscura va en el fondo; la cara o personaje protagonista lleva luz clara y no se tapa con manos ni elementos.
  - **Coherencia de tono (*vibe match*):** paleta, luz y energía deben prometer el mismo estilo que verá el espectador en `0–5 s` (no hype rojo/amarillo para un video *chill*).
  - **Bloqueos:** cero *split* diagonal sin contraste/propósito, cero recortes con borde blanco grueso sobre fondo saturado, cero flechas rojas de reflejo, cero *nametags* recortados, cero múltiples bloques de texto compitiendo, cero errores ortográficos y **cero imágenes IA genéricas de relleno**.
- **Specs** ([YouTube Help](https://support.google.com/youtube/answer/72431?hl=en)): 3840×2160 recomendado, 16:9, ancho mínimo 640, JPG o PNG, máx. 50 MB.
- **A/B en YouTube Studio** ([ayuda oficial](https://support.google.com/youtube/answer/16391400?hl=en)): hasta 3 combinaciones de título/miniatura; gana la de más **tiempo de visualización** (no CTR); hasta 2 semanas; solo escritorio con funciones avanzadas; no aplica a Shorts. Si alguna mide menos de 1280×720, todas se bajan a 480p.
