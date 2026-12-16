function trip_monogatari:ability/earth/place_temp_stone
execute positioned ~ ~1 ~ run function trip_monogatari:ability/earth/place_temp_stone
particle minecraft:block{block_state:"minecraft:stone"} ~ ~1.2 ~ 0.4 0.5 0.4 0.08 12
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.2] run damage @s 8 minecraft:mob_attack by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=trip_boss,distance=..2.2] run damage @s 4 minecraft:mob_attack by @p[tag=tm.caster_tmp]
effect give @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,distance=..2.2] minecraft:levitation 1 2 true
tag @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,distance=..2.2] add tm.hit_tmp
