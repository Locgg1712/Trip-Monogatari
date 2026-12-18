execute if score #nid tm.sr_node_id matches 1 run scoreboard players add @s tm.trial_bal 12
execute if score #nid tm.sr_node_id matches 2 run scoreboard players set @s tm.trial_bal 50
execute if score #nid tm.sr_node_id matches 3 run scoreboard players remove @s tm.trial_bal 10
playsound minecraft:item.bucket.fill player @s ~ ~ ~ 0.8 1.1
