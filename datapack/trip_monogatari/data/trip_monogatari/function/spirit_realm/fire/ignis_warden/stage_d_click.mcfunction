execute if score #nid tm.sr_node_id matches 1 run scoreboard players remove @s tm.trial_bal 12
execute if score #nid tm.sr_node_id matches 2 run scoreboard players set @s tm.trial_bal 50
execute if score #nid tm.sr_node_id matches 3 run scoreboard players add @s tm.trial_bal 10
playsound minecraft:block.lever.click player @s ~ ~ ~ 0.9 1.1
particle minecraft:smoke ~ ~1.2 ~ 0.4 0.4 0.4 0.03 8
