execute if score @s tm.rap_stk matches 1.. if score #now tm.misc >= @s tm.rap_exp run scoreboard players set @s tm.rap_stk 0
scoreboard players operation @s tm.rap_exp = #now tm.misc
scoreboard players add @s tm.rap_exp 160
execute if score #now tm.misc < @s tm.rap_cd if score @s tm.rap_stk matches 4.. run scoreboard players set @s tm.rap_stk 3
execute if score #now tm.misc < @s tm.rap_cd run return 0
scoreboard players add @s tm.rap_stk 1
execute unless score @s tm.rap_stk matches 4.. run return 0
scoreboard players set @s tm.rap_stk 0
scoreboard players operation @s tm.rap_cd = #now tm.misc
scoreboard players add @s tm.rap_cd 160
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] at @s run function trip_monogatari:whq/combat/hit_crystal_rapier
