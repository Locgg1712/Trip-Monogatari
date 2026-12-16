particle minecraft:flame ~ ~ ~ 0.65 0.65 0.65 0.05 16
particle minecraft:dust{color:[1.0,0.83,0.35],scale:1.4} ~ ~ ~ 0.5 0.5 0.5 0 8
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.4] run damage @s 12 minecraft:on_fire by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=trip_boss,distance=..2.4] run damage @s 6 minecraft:on_fire by @p[tag=tm.caster_tmp]
execute if score #el_boost tm.b_mod matches 1 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.4] run damage @s 3 minecraft:on_fire by @p[tag=tm.caster_tmp]
tag @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,distance=..2.4] add tm.hit_tmp
