execute if score @s tm.pswd_stk matches 1.. if score #now tm.misc >= @s tm.pswd_exp run scoreboard players set @s tm.pswd_stk 0
scoreboard players operation @s tm.pswd_exp = #now tm.misc
scoreboard players add @s tm.pswd_exp 160
execute if score #now tm.misc < @s tm.pswd_cd if score @s tm.pswd_stk matches 3.. run scoreboard players set @s tm.pswd_stk 2
execute if score #now tm.misc < @s tm.pswd_cd run return 0
scoreboard players add @s tm.pswd_stk 1
execute unless score @s tm.pswd_stk matches 3.. run return 0
scoreboard players set @s tm.pswd_stk 0
scoreboard players operation @s tm.pswd_cd = #now tm.misc
scoreboard players set #cd_add tm.misc 120
execute if score @s tm.whq_q matches 4 run scoreboard players set #cd_add tm.misc 108
scoreboard players operation @s tm.pswd_cd += #cd_add tm.misc
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] at @s run function trip_monogatari:whq/combat/hit_prismatic_sword
