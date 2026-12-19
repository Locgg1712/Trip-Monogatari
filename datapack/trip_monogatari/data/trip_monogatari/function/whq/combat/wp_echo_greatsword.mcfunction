execute if score @s tm.echo_stk matches 1.. if score #now tm.misc >= @s tm.echo_exp run scoreboard players set @s tm.echo_stk 0
scoreboard players operation @s tm.echo_exp = #now tm.misc
scoreboard players add @s tm.echo_exp 160
scoreboard players set #max_stk tm.misc 4
execute if score @s tm.whq_w matches 4 run scoreboard players set #max_stk tm.misc 3
scoreboard players operation #echo_cap tm.misc = #max_stk tm.misc
scoreboard players remove #echo_cap tm.misc 1
execute if score #now tm.misc < @s tm.echo_cd if score @s tm.echo_stk >= #max_stk tm.misc run scoreboard players operation @s tm.echo_stk = #echo_cap tm.misc
execute if score #now tm.misc < @s tm.echo_cd run return 0
scoreboard players add @s tm.echo_stk 1
execute unless score @s tm.echo_stk >= #max_stk tm.misc run return 0
scoreboard players set @s tm.echo_stk 0
scoreboard players operation @s tm.echo_cd = #now tm.misc
scoreboard players add @s tm.echo_cd 140
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,distance=..5.5] at @s run function trip_monogatari:whq/combat/hit_echo_greatsword
playsound minecraft:block.sculk_shrieker.shriek player @a[distance=..16] ~ ~ ~ 0.55 1.5
