particle minecraft:lava ~ ~0.4 ~ 1.5 0.4 1.5 0.1 24 force @a[distance=..32]
particle minecraft:explosion ~ ~0.8 ~ 0.4 0.4 0.4 0 2 force @a[distance=..32]
playsound minecraft:entity.generic.explode player @a[distance=..24] ~ ~ ~ 0.9 1.2
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..3.5] run effect give @s minecraft:slowness 3 1 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..3.5] run damage @s 4.0 trip_monogatari:rpg_magic
kill @s
