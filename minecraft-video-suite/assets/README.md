# Librería de Assets Compartidos (`assets/`)

Recursos reutilizables entre todos los episodios (los binarios pesados están ignorados en `.gitignore`).

| Carpeta | Contenido |
| :--- | :--- |
| `worlds/` | Mundos en `.blend` u `.obj`. El terreno de un episodio va en `episodes/<ep>/blender/terreno/`, recortado de una copia del save |
| `rigs/` | Rigs de Minecraft: **`Simple Rig - Boxscape-TheDuckCow.blend`** y **`Simple Slim Rig - Boxscape-TheDuckCow.blend`** (principales, estilo tráiler sin expresiones) |
| `texturepacks/` | **`BareBones/`** (`Bare Bones 1.4.12`, descomprimido + `.zip`, texturas limpias estilo tráiler) y **`BareSift/`** (el mismo estilo para The Sift) |
| `mods/` | Modelos, texturas y animaciones sacados del `.jar` de cada mod (`the_sift/`, con su licencia) |
| `hud-templates/` | Plantillas reutilizables de EffectCraft / FigCraft (contador, barra, timeline, mapa, tarjeta de dato) |
| `sfx/` | Junctions a `..\..\_shared\assets\sfx\` (`ui/`, `whooshes/`, `risers/`, `impacts/`, `foley/`, `memes/`) + carpeta local **`game-cues/`** (sonidos reconocibles de videojuegos, p. ej. kill sound de Apex Legends) |
| `music/` | Pistas instrumentales con licencia clara para tensión, historia y transiciones |
| `fonts/` | Fuentes OFL con carácter (Display + tabular para contadores/HUDs) |
