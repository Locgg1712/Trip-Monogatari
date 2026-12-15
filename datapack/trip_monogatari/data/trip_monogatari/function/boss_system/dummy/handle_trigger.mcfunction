execute if score @s tm_dummy matches 1 at @s run function trip_monogatari:boss_system/dummy/spawn
execute if score @s tm_dummy matches 2 at @s run function trip_monogatari:boss_system/dummy/clear
scoreboard players set @s tm_dummy 0
scoreboard players enable @s tm_dummy
