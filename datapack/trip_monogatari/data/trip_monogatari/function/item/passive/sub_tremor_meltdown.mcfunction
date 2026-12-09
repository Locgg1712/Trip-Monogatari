# Combo 3/3: Tan Chảy Lò Phản Ứng (Tremorzilla)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:sonic_boom ~ ~1.1 ~ 0 0 0 0 1 force
particle minecraft:happy_villager ~ ~1 ~ 2.4 0.8 2.4 0.15 45 force
playsound minecraft:entity.generic.explode player @a[distance=..24] ~ ~ ~ 0.85 1.35
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.0] run effect give @s minecraft:poison 4 1 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.0] run effect give @s minecraft:weakness 4 0 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.0] run damage @s 5.5 trip_monogatari:rpg_magic
