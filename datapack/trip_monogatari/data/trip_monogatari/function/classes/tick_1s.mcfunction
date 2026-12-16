# Wave D2: 1-second class tick (trigger dispatch, respawn sync, milestone SP, passive auras)
execute unless score #classes_d2 tm.cfg matches 1 run return 0
execute as @a at @s run function trip_monogatari:classes/player_tick_1s
