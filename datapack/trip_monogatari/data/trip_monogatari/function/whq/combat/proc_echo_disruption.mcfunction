execute store result score #roll tm.misc run random value 1..100
execute unless score #roll tm.misc matches ..15 run return 0
scoreboard players operation @s tm.ed_cd = #now tm.misc
scoreboard players add @s tm.ed_cd 160
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] at @s run function trip_monogatari:whq/combat/apply_echo_disruption
