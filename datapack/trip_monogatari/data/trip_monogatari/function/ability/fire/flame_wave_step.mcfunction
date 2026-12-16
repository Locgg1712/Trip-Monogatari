particle minecraft:flame ~ ~ ~ 1.1 0.35 1.1 0.04 14
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.6] run damage @s 7 minecraft:on_fire by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=trip_boss,distance=..2.6] run damage @s 4 minecraft:on_fire by @p[tag=tm.caster_tmp]
execute if score #el_boost tm.b_mod matches 1 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.6] run damage @s 2 minecraft:on_fire by @p[tag=tm.caster_tmp]
tag @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,distance=..2.6] add tm.hit_tmp
