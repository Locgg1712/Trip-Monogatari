particle minecraft:spore_blossom_air ~ ~0.8 ~ 2.0 0.6 2.0 0.04 35 force @a[distance=..32]
playsound minecraft:entity.wither.shoot player @a[distance=..24] ~ ~ ~ 0.6 1.35
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run effect give @s minecraft:poison 4 0 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run damage @s 2.5 trip_monogatari:rpg_magic
