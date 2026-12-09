# Execute Shield Ability: Thánh Quang Hồi Sinh
execute store result score @s tm.shield_cd run time query gametime
particle minecraft:end_rod ~ ~1.2 ~ 2.0 0.9 2.0 0.08 36 force
particle minecraft:heart ~ ~1.8 ~ 1.2 0.4 1.2 0.05 8 force
playsound minecraft:block.beacon.power_select player @a[distance=..20] ~ ~ ~ 0.8 1.5
playsound minecraft:entity.player.levelup player @a[distance=..16] ~ ~ ~ 0.55 1.6
effect give @a[distance=..5.0] minecraft:instant_health 1 0 true
effect give @a[distance=..5.0] minecraft:regeneration 3 1 true
execute as @e[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.0] run damage @s 5.0 trip_monogatari:rpg_magic
