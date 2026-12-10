playsound minecraft:block.beacon.activate player @a[distance=..28] ~ ~ ~ 1.1 1.35
particle minecraft:end_rod ~ ~0.5 ~ 2.2 0.8 2.2 0.06 42 force
particle minecraft:heart ~ ~1.6 ~ 1.4 0.3 1.4 0.04 10 force
effect give @a[distance=..5.0] minecraft:regeneration 4 0 true
effect give @a[distance=..5.0] minecraft:resistance 3 0 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.0] run damage @s 3.0 trip_monogatari:rpg_magic
