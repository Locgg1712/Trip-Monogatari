# Combo 3/3: Bãi Mìn Redstone (Redstone Golem)
scoreboard players set @p[distance=..7] tm.combo 0
particle minecraft:lava ~ ~0.6 ~ 1.8 0.4 1.8 0.1 24 force
particle minecraft:explosion ~ ~1 ~ 0.5 0.5 0.5 0 2 force
playsound minecraft:entity.generic.explode player @a[distance=..20] ~ ~ ~ 0.65 1.2
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run effect give @s minecraft:slowness 3 1 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run damage @s 4.0 trip_monogatari:rpg_magic
