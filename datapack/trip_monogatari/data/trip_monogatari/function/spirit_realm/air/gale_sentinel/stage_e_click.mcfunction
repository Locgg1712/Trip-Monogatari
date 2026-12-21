execute if score #nid tm.sr_node_id matches 1 run scoreboard players set @s tm.trial_carry 1
execute if score #nid tm.sr_node_id matches 1 run playsound minecraft:block.chain.place player @s ~ ~ ~ 0.9 1.3
execute if score #nid tm.sr_node_id matches 1 run tellraw @s [{"text":"[🪢 Dây Neo Gió] ","color":"aqua","bold":true},{"text":"Đã khóa dây neo an toàn! Giờ hãy tiến tới chạm Cột Mắt Gió.","color":"green"}]
execute if score #nid tm.sr_node_id matches 2 if score @s tm.trial_carry matches 1 run return run function trip_monogatari:spirit_realm/air/gale_sentinel/confirm
execute if score #nid tm.sr_node_id matches 2 unless score @s tm.trial_carry matches 1 run scoreboard players add @s tm.trial_fails 1
execute if score #nid tm.sr_node_id matches 2 unless score @s tm.trial_carry matches 1 run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
execute if score #nid tm.sr_node_id matches 2 unless score @s tm.trial_carry matches 1 run tellraw @s [{"text":"[Gale Sentinel] ","color":"red","bold":true},{"text":"Gió nâng đã đỡ ngươi khỏi cú nhảy liều lĩnh! Tự do đi cùng tỉnh thức — hãy kích hoạt [Dây Neo Gió An Toàn] trước!","color":"yellow"}]
execute if score #nid tm.sr_node_id matches 2 unless score @s tm.trial_carry matches 1 run execute if score @s tm.trial_fails matches 2 run function trip_monogatari:spirit_realm/air/gale_sentinel/hint
execute if score #nid tm.sr_node_id matches 2 unless score @s tm.trial_carry matches 1 run execute if score @s tm.trial_fails matches 4 run function trip_monogatari:spirit_realm/air/gale_sentinel/hint
