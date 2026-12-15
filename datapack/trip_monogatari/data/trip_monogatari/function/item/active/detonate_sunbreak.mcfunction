particle minecraft:explosion_emitter ~ ~0.8 ~ 0.3 0.3 0.3 0 1 force @a[distance=..36]
particle minecraft:lava ~ ~0.7 ~ 1.8 0.7 1.8 0.12 32 force @a[distance=..36]
playsound minecraft:entity.generic.explode player @a[distance=..24] ~ ~ ~ 1.0 0.75
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run data modify entity @s Fire set value 80s
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run damage @s 5.5 trip_monogatari:rpg_magic
kill @s
