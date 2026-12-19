execute if score #w2_mobs tm.cfg matches 1 as @a at @s as @e[type=minecraft:creeper,tag=!tm.w2_checked,tag=!trip_boss,tag=!smithed.entity,distance=..48] at @s run function trip_monogatari:mod_wave2/mobs/scan_creeper
execute if score #w2_mobs tm.cfg matches 1 as @a at @s as @e[type=minecraft:enderman,tag=!tm.w2_checked,tag=!trip_boss,tag=!smithed.entity,distance=..48] at @s run function trip_monogatari:mod_wave2/mobs/scan_enderman
execute as @a at @s run function trip_monogatari:mod_wave2/titles/check_player
execute as @a[gamemode=survival] at @s run function trip_monogatari:mod_wave2/oceans/pressure_player_2s
