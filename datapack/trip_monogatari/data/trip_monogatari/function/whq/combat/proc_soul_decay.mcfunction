execute store result score #roll tm.misc run random value 1..100
execute unless score #roll tm.misc matches ..20 run return 0
scoreboard players operation @s tm.sd_cd = #now tm.misc
scoreboard players add @s tm.sd_cd 160
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] run tag @s add tm.whq.soul_decay
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] run scoreboard players set @s tm.sd_ticks 4
execute at @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] run particle minecraft:soul ~ ~1 ~ 0.35 0.4 0.35 0.02 10
