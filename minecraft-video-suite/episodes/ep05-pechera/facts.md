# Fact check: ep05-pechera

Verificado el 2026-12-26 en `mielon-s-the-sift-2.0.6-mc26.3-fabric.jar` (JSONs, estructuras `.nbt`, texturas y bytecode vía `javap`) y reglas de Minecraft base. No se probó dentro del juego corriendo.

## Pasada 1 y 2 — Afirmaciones verificadas

### Ichor y armadura

| Afirmación / dato | Tipo | Seguridad | ¿Puede cambiar? | Fuente y evidencia | Veredicto |
| :-- | :-- | :-- | :-- | :-- | :-- |
| El daño del ichor ignora armadura, encantamientos, escudo y tiempo de invulnerabilidad | Mecánica | Alta | Sí (updates) | `data/minecraft/tags/damage_type/bypasses_*.json` incluyen `the_sift:ichor_soul_drain` | **CONFIRMADO** — la netherita encantada no protege |
| Sin `Soul Absorption` pega cada 10 ticks: 0,5 / 1 / 1,5 / 2 de daño según dificultad (pacífico a difícil); con lluvia, la mitad | Número | Alta | Sí | `IchorRegeneration.tick` y `contactDamage` | **CONFIRMADO** — en difícil, 20 de vida duran ~5 s |
| Mensaje de muerte en español del mod: «%1$s fue drenado por las almas del Ichor» (en inglés: «was drained by the souls of Ichor») | Texto | Alta | Sí | `assets/the_sift/lang/es_ar.json` y `en_us.json` (`death.attack.ichor_soul_drain`) | **CONFIRMADO** |
| Nivel I de `Soul Absorption`: no hace daño ni cura | Mecánica | Alta | Sí | `IchorRegeneration.tick` (`absorptionLevel < 2`) | **CONFIRMADO** |
| Nivel II de `Soul Absorption`: da `Regeneración I` mientras toca el líquido | Mecánica | Alta | Sí | `IchorRegeneration.tick` y `refresh` (`MobEffects.REGENERATION`, 101 ticks) | **CONFIRMADO** |
| Velocidad de cura: medio corazón cada 2,5 s | Número | Alta | No (base) | `Regeneración I` de Minecraft base | **CONFIRMADO** — el guion dice «lento, pero subían» y el video comprime el tiempo |
| Partículas de almas entrando al cuerpo (`ICHOR_SOUL_BODY`) al curarse en el charco | Visual | Alta | Sí | `IchorRegeneration.tick` (líneas 275–341 y 498–573): `bodySouls` solo se llama en `bottleEffect` / `drink`, **no** al tocar el charco | **NO OCURRE EN EL CHARCO** — en el charco solo se ven burbujas/almas del líquido y suben los corazones |

### El encantamiento y el yunque

| Afirmación / dato | Tipo | Seguridad | ¿Puede cambiar? | Fuente y evidencia | Veredicto |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `Absorción de almas` (`Soul Absorption`) va en cualquier pechera, netherita incluida; máximo nivel II | Mecánica | Alta | Sí | `data/the_sift/enchantment/soul_absorption.json`, `soul_absorption_chestplates.json` y `es_ar.json` | **CONFIRMADO** |
| No sale en la mesa de encantamientos | Mecánica | Alta | Sí | El mod no lo agrega a etiquetas de mesa; solo a `#the_sift:structure_random_loot` y `sculkers_lair.json` | **CONFIRMADO** en datos (sin probar en juego) |
| Poner un libro de nivel II en una pechera nueva en un yunque cuesta 4 niveles | Número | Alta | Sí | `soul_absorption.json` (`anvil_cost: 4`); regla base de libro en yunque: `max(1, 4 // 2) × nivel 2 = 4` niveles (más penalización previa si la pechera ya tenía usos) | **CONFIRMADO** para pechera nueva de netherita |
| Los cofres de la guarida de los Sculkers pueden dar el libro de `Soul Absorption` (nivel I o II al azar) | Probabilidad | Alta | Sí | `data/the_sift/loot_table/chests/sculkers_lair.json`: pool específico de **20 %** (`chance: 0.2`) + pool de **30 %** en `#the_sift:structure_random_loot`. Usado en cofres de `mini_room_1..6`, `first_connector_3`, `first_corridor_4`, `second_connector_3`, `second_corridor_4`, `third_corridor_4` y `sculkers_lair_guaranteed.json` (cuartos tesoro) | **CONFIRMADO (corregido)** — NO es 100 % fijo; el guion muestra a Steve abriendo dos cofres con chatarra antes de encontrar el libro en el tercero |

### Camino, biomas y mobs

| Afirmación / dato | Tipo | Seguridad | ¿Puede cambiar? | Fuente y evidencia | Veredicto |
| :-- | :-- | :-- | :-- | :-- | :-- |
| Hay campamentos abandonados en Bosque de coral (`Coral Forest`), `Coral Meadow`, `Overgrown` y `Wastes` | Estructura | Alta | Sí | `has_structure/abandoned_camp_*.json` y `es_ar.json` (`Bosque de coral`) | **CONFIRMADO** |
| El cofre secreto del campamento da el «Mapa de la guarida de los Sculkers del sift» (`Buried Sculkers' Lair Sift Map`) y un libro encantado aleatorio | Botín | Alta | Sí | `abandoned_camp_coral_secret_chest.json` (presente en `base_3.nbt` y `addon_1,2,7,8,9,10,11.nbt`) | **CONFIRMADO** |
| La guarida de los Sculkers se genera enterrada en `Corrupted Sift` | Estructura | Alta | Sí | `has_structure/sculkers_lair.json` y `.nbt` (habitada por `Scavenger`, `Stalker`, `Dark Sniffer` y `Monarch`) | **CONFIRMADO** |
| En la guarida hay Stalkers y Scavengers; algunas salas tienen Dark Sniffer o sensores de sculk, y una es del Monarch | Estructura | Alta | Sí | `structure/sculkers_lair/parts/*.nbt` | **CONFIRMADO** en datos; cuántos salen, sin confirmar |
| La guarida tiene ichor dentro | Estructura | Alta | Sí | `structure/sculkers_lair/parts/*.nbt` | **CONFIRMADO** en datos |
| La netherita sí protege de las garras del Stalker | Mecánica | Alta | Sí | Solo el ichor está en `bypasses_armor` | **CONFIRMADO** en datos |
| Los Scavengers disparan almas | Mob | Alta | Sí | `ScavengerProjectileEntity.class` (`indirectMagic`, `6.0f`) | **CONFIRMADO**: `ScavengerProjectileEntity` hace 6 de daño (3 corazones) como magia indirecta, que ignora la armadura |
| El Echo Golem se arma con soulshale pulida abajo y calabaza tallada (o linterna de calabaza) arriba | Mecánica | Alta | Sí | `EchoGolemSummoning` | **CONFIRMADO**; no comprueba dimensión, sin probar en el juego |
| La soulshale pulida sale de soulshale y es un bloque de la guarida | Bloque | Alta | Sí | `recipe/polished_soulshale.json`, piezas de la guarida | **CONFIRMADO** |
| El Echo Golem llama al Singer para darle un bloque de alma, y con el Singer se intercambia | Mecánica | Alta | Sí | `EchoGolemEntity`, `SoulExchangeManager.requestSinger`, avances del mod | **CONFIRMADO**: solo lo llama si ya carga un bloque de alma y está en la superficie; lo intenta cada 30 ticks (1,5 s). Uno recién armado no trae bloque: primero tiene que encontrarlo. En el video es inmediato |
| El Echo Golem aparece de golpe y ya de pie: los dos bloques se rompen con sus partículas y no hay animación de levantarse | Mecánica | Media | Sí | `EchoGolemSummoning.trySpawn`, `echo_golem.animation.json` | **CONFIRMADO** en datos. En el video aparece con la pose `sit` del mod y se levanta |
| El Singer tarda 7,4 s en salir del suelo y aparece a entre 6 y 12 bloques del golem | Mecánica | Media | Sí | `SoulExchangeManager`, animación `appear` | **CONFIRMADO** en datos. En el video sale en 3 s y a unos 2 bloques |
| El Echo Golem no tiene animación de cantar, solo sonidos de ambiente | Mob | Baja | Sí | `echo_golem.animation.json` | **CONFIRMADO** en datos. En el video se mece y suelta notas |
| El `Blub` es inmune al ichor | Mecánica | Alta | Sí | Etiqueta `ichor_immune` (`ep04-sift`) | **CONFIRMADO** |
| Hay variantes visuales de `Blub` y los Blubs pueden apilarse uno encima del otro | Mob / mecánica | Alta | Sí | `BlubVariant.class` (`DEFAULT` celeste `#79c0f4`, `MEADOWS` durazno/turquesa `#e1b998`/`#5db6af`, `CARAPACE` verde menta/coral `#a9d9b7`/`#c77773`; extra `blub_mielon` blanco/fucsia); `BlubTowerBodyControlMixin.class`, animación `stack_support` y avance `Now That's a Stack` | **CONFIRMADO** — el segundo Blub será variante `MEADOWS` (durazno/turquesa) |

## Pasada 3 — Test del escéptico («bueno, en realidad…»)

| Objeción probable en comentarios | Verificación | Cómo se blinda en el guion |
| :-- | :-- | :-- |
| «Bueno, en realidad un Tótem de la Inmortalidad sí te salva en el ichor» | Cierto: el mod tiene el avance `stronger_than_gods` por usar Tótem en ichor. | El hook habla solo de **netherita encantada / armadura** («Ni con netherita encantada sobrevives a este charco»), nunca dice que nada del juego sirva. |
| «Bueno, en realidad `Soul Absorption I` no cura, solo evita el daño» | Cierto: hace falta nivel II para `Regeneración I`. | El libro/yunque en escena corresponde al libro de nivel II (4 niveles exactos sobre pechera nueva) y nunca afirmamos que nivel I cure. |
| «Bueno, en realidad cura súper lento, no instantáneo» | Cierto: `Regeneración I` recupera medio corazón cada 2,5 s. | Steve lo reconoce en voz alta con humor seco («Lento, pero subían») mientras la animación comprime el tiempo. |
| «Bueno, en realidad el libro no sale siempre en el cofre de la guarida» | Cierto: tiene 20 % en el pool dedicado (+30 % en random loot). | Steve abre dos cofres con chatarra antes de encontrar el libro en el tercero; nunca decimos que esté garantizado. |
| «Bueno, en realidad el libro también puede salir en el cofre secreto del campamento» | Cierto: `#structure_random_loot` lo incluye, aunque mezclado con todos los encantamientos vanilla. | Nunca decimos que la guarida sea el único sitio; Steve simplemente sigue el mapa del cofre secreto. |
| «¿Y por qué no puso cinco bloques de tierra para cruzar el charco?» | Objeción clásica de jugadores de Minecraft. | Steve **no** busca el libro para cruzar un charquito: prueba la netherita confiado en el primer charco, descubre que lo daña igual, y saquea el campamento buscando cómo aguantar la dimensión. |
| «El Singer no aparece en una casa» | Cierto sin motivo: llega por cuerno, por Echo Golem o huevo. | En el guion lo llama el Echo Golem que Steve arma sin querer. |
| «Esto es un mod, no es Minecraft oficial todavía» | Cierto: `Mielon's The Sift` 2.0.6; versión oficial anunciada para 2027. | Nunca se afirma que sea oficial; se menciona el mod en la descripción al publicar. |

## Ficción declarada (narrativa del episodio)

- El gancho de la muerte en el segundo 0 es demostrativo y queda fuera de la línea temporal del episodio (Steve aclara «Yo no lo sabía» al arrancar la historia).
- Frijol deja de roncar por echar de menos a otro Blub y ambos terminan durmiendo en la cama de Steve.
- El Echo Golem canta y llama al Singer al instante, sin bloque de alma, y Steve no sabe que la calabaza sobre el bloque crea un golem.

## Pendiente del usuario (solo se sabe jugando)

- Armar el Echo Golem en el Overworld y ver si aparece.
- Darle o dejarle cerca un bloque de alma y medir cuánto tarda en llegar el Singer, y si llega fuera del Sift.
