particle minecraft:splash ~ ~ ~ 0.35 0.35 0.35 0.08 12
particle minecraft:dust{color:[0.44,0.86,0.92],scale:1.1} ~ ~ ~ 0.25 0.25 0.25 0 6
execute unless score #el_weak tm.b_mod matches 1 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.0] run damage @s 7 minecraft:magic by @p[tag=tm.caster_tmp]
execute if score #el_weak tm.b_mod matches 1 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.0] run damage @s 4 minecraft:magic by @p[tag=tm.caster_tmp]
execute as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=trip_boss,distance=..2.0] run damage @s 4 minecraft:magic by @p[tag=tm.caster_tmp]
execute if score #el_boost tm.b_mod matches 1 as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,tag=!trip_boss,distance=..2.0] run damage @s 2 minecraft:magic by @p[tag=tm.caster_tmp]
effect give @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,tag=!tm.hit_tmp,distance=..2.0] minecraft:slowness 3 1 false
tag @e[type=!#trip_monogatari:invalid_targets,tag=!tm.caster_tmp,distance=..2.0] add tm.hit_tmp
