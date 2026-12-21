scoreboard players operation #arch tm.misc = @s tm.trial_sub
execute if score #nid tm.sr_node_id = #arch tm.misc run scoreboard players add @s tm.sr_trial_prog 1
execute if score #nid tm.sr_node_id = #arch tm.misc run playsound minecraft:entity.breeze.wind_burst player @s ~ ~ ~ 0.6 1.3
execute if score #nid tm.sr_node_id = #arch tm.misc if score @s tm.sr_trial_prog matches 1 run scoreboard players set @s tm.trial_sub 3
execute if score #nid tm.sr_node_id = #arch tm.misc if score @s tm.sr_trial_prog matches 2 run scoreboard players set @s tm.trial_sub 2
execute if score #nid tm.sr_node_id = #arch tm.misc run tellraw @s [{"text":"[🌬 Lắng Nghe Gió] ","color":"aqua","bold":true},{"text":"Bạn đã đọc đúng hướng gió (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)!","color":"white"}]
execute unless score #nid tm.sr_node_id = #arch tm.misc run scoreboard players add @s tm.trial_fails 1
execute unless score #nid tm.sr_node_id = #arch tm.misc run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
execute unless score #nid tm.sr_node_id = #arch tm.misc run tellraw @s [{"text":"[Gale Sentinel] ","color":"red","bold":true},{"text":"Luồng gió không thổi qua cổng này — hãy quan sát cổng có dải mây trắng đang bay!","color":"yellow"}]
execute unless score #nid tm.sr_node_id = #arch tm.misc run execute if score @s tm.trial_fails matches 2 run function trip_monogatari:spirit_realm/air/gale_sentinel/hint
execute unless score #nid tm.sr_node_id = #arch tm.misc run execute if score @s tm.trial_fails matches 4 run function trip_monogatari:spirit_realm/air/gale_sentinel/hint
execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_a_done
