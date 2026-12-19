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

Con el master aprobado por `video-jury`, saca 3–5 variantes. **Una palanca por variante** (si cambias todo, no sabes qué funcionó):

| Palanca | Ejemplo |
| :-- | :-- |
| Hook en texto | otra pregunta u otra cifra |
| Primer frame | resultado, cara o detalle en vez del planteamiento |
| Orden | payoff adelantado como apertura fría |
| Ritmo | cortes más densos, menos pausas, duración menor |
| Captions | posición, tamaño, palabra por palabra o frase |
| Audio | otra música o SFX en el hook |

- La identidad del canal no cambia: mismas 2 fuentes, 3 colores e `IMPECCABLE-VIDEO-FLOOR.md`.
- La variante tiene que **notarse** en los primeros 3 s. No subas copias casi idénticas, y nunca contenido ajeno (Instagram deja de recomendar cuentas que republican).
- Exporta como `exports/<ep>_v2.mp4`, `_v3.mp4`… y pasa cada uno por `tools/qa-export.ps1`.
- Anota cada una en `episodes/<ep>/variants.csv`, lee a las 24 h y 72 h, comparte la ganadora y lleva la regla aprendida a `script-track`.

## 3. Miniaturas (video largo)

La miniatura es lo primero que se ve: decide el clic y fija la promesa que el hook debe cumplir.

- **Referencias:** capturas reales del nicho en `references/thumbnails/` (solo locales) y una fila por cada una en `references/thumbnails/refs.csv` (`file,url,views,por_que_funciona`). Sin referencias, pídelas antes de diseñar.
- **Sistema:** 2–3 plantillas reutilizables en `assets/thumbnail-templates/` (FigCraft). Salidas del episodio en `episodes/<ep>/thumbnails/`.
- **Variantes:** 3 **conceptos** distintos (sujeto, emoción, antes/después, objeto en juego), no 3 colores del mismo. Texto de 0–4 palabras que no repita el título. Revisa que se entienda reducida a 320 px de ancho.
- **Specs** ([YouTube Help](https://support.google.com/youtube/answer/72431?hl=en)): 3840×2160 recomendado, 16:9, ancho mínimo 640, JPG o PNG, máx. 50 MB.
- **A/B en YouTube Studio** ([ayuda oficial](https://support.google.com/youtube/answer/16391400?hl=en)): hasta 3 combinaciones de título/miniatura; gana la de más **tiempo de visualización** (no CTR); hasta 2 semanas; solo escritorio con funciones avanzadas; no aplica a Shorts. Si alguna mide menos de 1280×720, todas se bajan a 480p.
