particle minecraft:sonic_boom ~ ~1.0 ~ 0 0 0 0 1 force @a[distance=..36]
particle minecraft:happy_villager ~ ~0.8 ~ 2.2 0.7 2.2 0.14 45 force @a[distance=..36]
playsound minecraft:entity.generic.explode player @a[distance=..28] ~ ~ ~ 1.0 1.25
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.0] run effect give @s minecraft:weakness 4 0 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.0] run damage @s 8.0 trip_monogatari:rpg_magic
kill @s
