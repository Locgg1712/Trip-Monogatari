execute if block ~ ~ ~ #minecraft:replaceable run setblock ~ ~ ~ minecraft:chiseled_polished_blackstone
execute unless block ~ ~ ~ #trip_monogatari:altar_bases if block ~ ~1 ~ #minecraft:replaceable run setblock ~ ~1 ~ minecraft:chiseled_polished_blackstone
execute if block ~ ~ ~ #trip_monogatari:altar_bases positioned ~ ~1.0 ~ run function trip_monogatari:altar/place_entities
execute unless block ~ ~ ~ #trip_monogatari:altar_bases if block ~ ~1 ~ #trip_monogatari:altar_bases positioned ~ ~2.0 ~ run function trip_monogatari:altar/place_entities
tag @n[type=marker,tag=tm.forge_altar,distance=..2.5] add tm.altar_victory
