execute store result score @s tm.shield_cd run time query gametime
particle minecraft:sweep_attack ~ ~1 ~ 1.2 0.3 1.2 0 4 force
particle minecraft:crit ~ ~1 ~ 1.4 0.5 1.4 0.15 20 force
playsound minecraft:item.shield.block player @a[distance=..16] ~ ~ ~ 1.0 0.85
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..3.5] run effect give @s minecraft:slowness 3 0 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..3.5] run damage @s 3.0 trip_monogatari:rpg_magic
effect give @s minecraft:resistance 2 0 true
