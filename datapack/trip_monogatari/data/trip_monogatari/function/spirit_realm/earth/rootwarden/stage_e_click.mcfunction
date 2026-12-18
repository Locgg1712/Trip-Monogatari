execute if score #nid tm.sr_node_id matches 3 run scoreboard players set @s tm.tr_e_k1 0
execute if score #nid tm.sr_node_id matches 3 run scoreboard players set @s tm.tr_e_k2 0
execute if score #nid tm.sr_node_id matches 3 run scoreboard players add @s tm.trial_fails 1
execute if score #nid tm.sr_node_id matches 3 run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
execute if score #nid tm.sr_node_id matches 3 run tellraw @s [{"text":"[Rootwarden] ","color":"red","bold":true},{"text":"Rootwarden lặng lẽ lắc đầu: 'Khi nền móng chung sụp đổ, kho báu riêng cũng chôn vùi theo. Hãy đặt 2 Lõi Khóa cho Nền Móng và Cầu Đá Chung.'","color":"yellow"}]
execute if score #nid tm.sr_node_id matches 3 run execute if score @s tm.trial_fails matches 2 run function trip_monogatari:spirit_realm/earth/rootwarden/hint
execute if score #nid tm.sr_node_id matches 3 run execute if score @s tm.trial_fails matches 4 run function trip_monogatari:spirit_realm/earth/rootwarden/hint
execute if score #nid tm.sr_node_id matches 3 run return 0
execute if score #nid tm.sr_node_id matches 1 run scoreboard players set @s tm.tr_e_k1 1
execute if score #nid tm.sr_node_id matches 2 run scoreboard players set @s tm.tr_e_k2 1
playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 0.8 1.25
scoreboard players set @s tm.sr_trial_prog 0
execute if score @s tm.tr_e_k1 matches 1.. run scoreboard players add @s tm.sr_trial_prog 1
execute if score @s tm.tr_e_k2 matches 1.. run scoreboard players add @s tm.sr_trial_prog 1
tellraw @s [{"text":"[✦ Điều Ngươi Để Lại] ","color":"green","bold":true},{"text":"Đã gia cố công trình chung (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/2 Lõi Khóa)!","color":"white"}]
execute if score @s tm.sr_trial_prog matches 2.. run function trip_monogatari:spirit_realm/earth/rootwarden/confirm
