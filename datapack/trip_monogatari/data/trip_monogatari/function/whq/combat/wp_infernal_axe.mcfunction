execute if score #now tm.misc < @s tm.iaxe_cd run return 0
execute store result score #roll tm.misc run random value 1..100
execute unless score #roll tm.misc matches ..15 run return 0
scoreboard players operation @s tm.iaxe_cd = #now tm.misc
scoreboard players add @s tm.iaxe_cd 140
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] run data modify entity @s Fire set value 60s
execute at @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] run particle minecraft:flame ~ ~1.0 ~ 0.3 0.3 0.3 0.03 10
