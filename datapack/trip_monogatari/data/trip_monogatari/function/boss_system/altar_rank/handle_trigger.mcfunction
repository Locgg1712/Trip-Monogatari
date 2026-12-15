execute if score @s tm_rank matches 1 run dialog show @s trip_monogatari:altar_rank
execute if score @s tm_rank matches 2 run function trip_monogatari:boss_system/altar_rank/upgrade
scoreboard players set @s tm_rank 0
scoreboard players enable @s tm_rank
