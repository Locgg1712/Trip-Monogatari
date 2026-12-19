scoreboard players enable @s tm_dialog
scoreboard players enable @s tm_waystone
scoreboard players enable @s tm_curios
scoreboard players enable @s tm_char
scoreboard players enable @s tm_skill
scoreboard players enable @s tm_rank
scoreboard players enable @s tm_dummy
scoreboard players enable @s tm_class
scoreboard players enable @s tm_fish
scoreboard players enable @s tm_compass
scoreboard players enable @s tm_titles
execute unless score @s tm.pid matches 1.. run function trip_monogatari:survival/assign_pid
execute if score @s tm.ws_cd matches 46.. run scoreboard players set @s tm.ws_cd 45
execute if score @s tm.ws_cd matches 1.. run scoreboard players remove @s tm.ws_cd 1
execute if score #fast_leaf_decay tm.cfg matches 1 if score @s tm.fld_cd matches 1.. run scoreboard players remove @s tm.fld_cd 1
execute if score #fast_leaf_decay tm.cfg matches 1 unless score @s tm.fld_cd matches 1.. if items entity @s weapon.mainhand #minecraft:axes run function trip_monogatari:mechanic/fast_leaf_decay/sweep_around
execute if score #end_remastered tm.cfg matches 1 if items entity @s weapon.mainhand minecraft:echo_shard[minecraft:custom_data~{"trip_monogatari:is_end_eye":true}] run function trip_monogatari:end_remastered/portal/scan_nearby
execute if score #end_remastered tm.cfg matches 1 if items entity @s weapon.* minecraft:ender_eye run function trip_monogatari:end_remastered/portal/scan_nearby
execute if entity @e[type=item,distance=..6] run function trip_monogatari:altar/scan_core_nearby
execute if score #tick_2s tm.clock matches 0 run function trip_monogatari:survival/thirst_temp/tick_2s
function trip_monogatari:whq/combat/tick_1s
function trip_monogatari:character/tick_1s
function trip_monogatari:boss_system/plague/tick_1s
function trip_monogatari:item/relic/tick_1s
