execute if score #now tm.misc < @s tm.shammer_cd run return 0
execute store result score #roll tm.misc run random value 1..100
execute unless score #roll tm.misc matches ..20 run return 0
scoreboard players operation @s tm.shammer_cd = #now tm.misc
scoreboard players add @s tm.shammer_cd 120
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,tag=!trip_boss,distance=..5.5] run effect give @s minecraft:slowness 2 1 true
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,tag=!trip_boss,distance=..5.5] run effect give @s minecraft:weakness 2 0 true
playsound minecraft:block.anvil.land player @a[distance=..16] ~ ~ ~ 0.5 0.75
