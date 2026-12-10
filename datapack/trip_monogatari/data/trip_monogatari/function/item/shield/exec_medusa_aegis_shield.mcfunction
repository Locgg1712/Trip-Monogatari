execute store result score @s tm.shield_cd run time query gametime
particle minecraft:happy_villager ~ ~1.2 ~ 1.6 0.5 1.6 0.08 24 force
playsound minecraft:block.deepslate.break player @a[distance=..16] ~ ~ ~ 1.1 0.75
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run effect give @s minecraft:slowness 3 2 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.0] run damage @s 2.5 trip_monogatari:rpg_magic
