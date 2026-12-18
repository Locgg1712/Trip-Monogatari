execute if score #nid tm.sr_node_id matches 1 run scoreboard players add @s tm.tr_a_l1 1
execute if score #nid tm.sr_node_id matches 2 run scoreboard players add @s tm.tr_a_l2 1
execute if score #nid tm.sr_node_id matches 3 run scoreboard players add @s tm.tr_a_l3 1
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.3
scoreboard players set @s tm.sr_trial_prog 0
execute if score @s tm.tr_a_l1 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.tr_a_l2 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.tr_a_l3 matches 2.. run scoreboard players add @s tm.sr_trial_prog 1
title @s actionbar [{"text":"🔭 Ba Chân Trời Cộng Hưởng: ","color":"aqua","bold":true},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3","color":"white"}]
execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_c_done
