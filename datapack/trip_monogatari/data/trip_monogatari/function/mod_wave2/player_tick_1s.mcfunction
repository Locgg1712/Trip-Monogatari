execute if score @s tm.w2_comp_cd matches 1.. run scoreboard players remove @s tm.w2_comp_cd 1
execute if score @s tm.w2_title_cd matches 1.. run scoreboard players remove @s tm.w2_title_cd 1
execute if score @s tm.w2_press_hint_cd matches 1.. run scoreboard players remove @s tm.w2_press_hint_cd 1
execute if score @s tm.w2_salvage_cd matches 1.. run scoreboard players remove @s tm.w2_salvage_cd 1
function trip_monogatari:mod_wave2/oceans/scuba_player_1s
function trip_monogatari:mod_wave2/oceans/salvage_check_1s
execute if score #w2_mobs tm.cfg matches 1 as @e[type=minecraft:creeper,tag=tm.w2_creeper,distance=..20] at @s run function trip_monogatari:mod_wave2/mobs/tick_creeper_1s
execute if score #w2_mobs tm.cfg matches 1 as @e[type=minecraft:enderman,tag=tm.w2_enderman,distance=..20] at @s run function trip_monogatari:mod_wave2/mobs/tick_enderman_1s
