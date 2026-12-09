# Execute Shield Ability: Ánh Nhìn Hóa Đá
execute store result score @s tm.shield_cd run time query gametime
particle minecraft:happy_villager ~ ~1.2 ~ 1.8 0.6 1.8 0.1 28 force
particle minecraft:smoke ~ ~1 ~ 1.5 0.5 1.5 0.05 18 force
playsound minecraft:block.deepslate.break player @a[distance=..16] ~ ~ ~ 1.1 0.7
playsound minecraft:entity.elder_guardian.curse player @a[distance=..16] ~ ~ ~ 0.45 1.5
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run effect give @s minecraft:slowness 3 3 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run effect give @s minecraft:weakness 3 0 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run effect give @s minecraft:mining_fatigue 4 1 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..4.5] run damage @s 3.5 trip_monogatari:rpg_magic
