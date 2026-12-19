advancement revoke @s only trip_monogatari:event/wave1_totem_inferno
tag @s add tm.w1_atk
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4] at @s run function trip_monogatari:mod_wave1/totem_inferno_hit
particle minecraft:flame ~ ~0.6 ~ 1.8 0.35 1.8 0.08 40 force
playsound minecraft:entity.blaze.shoot player @a[distance=..20] ~ ~ ~ 1.0 0.85
tag @s remove tm.w1_atk
