execute unless score @s tm.sfrags matches 1.. run return 0
scoreboard players operation #sr_use tm.misc = @s tm.sfrags
scoreboard players set @s tm.sfrags 0
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] at @s run function trip_monogatari:whq/combat/hit_soul_reaper
