execute if score #nid tm.sr_node_id matches 1..3 run kill @n[type=minecraft:interaction,tag=tm.water_prism,distance=..4.5]
execute if score #nid tm.sr_node_id matches 1..3 run scoreboard players add @s tm.trial_carry 1
execute if score #nid tm.sr_node_id matches 1..3 run playsound minecraft:block.conduit.activate player @s ~ ~ ~ 0.7 1.3
execute if score #nid tm.sr_node_id matches 1..3 run tellraw @s [{"text":"[💎 Kho Chìm] ","color":"aqua","bold":true},{"text":"Đã thu thập Lăng Kính (","color":"white"},{"score":{"name":"@s","objective":"tm.trial_carry"},"color":"green"},{"text":"/3) — hãy mang về Bệ Lưu Trữ!","color":"white"}]
execute if score #nid tm.sr_node_id matches 4 run effect give @s minecraft:water_breathing 45 0 true
execute if score #nid tm.sr_node_id matches 4 if score @s tm.trial_carry matches 3.. run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_c_done
execute if score #nid tm.sr_node_id matches 4 unless score @s tm.trial_carry matches 3.. run tellraw @s [{"text":"[🫧 Bệ Lưu Trữ] ","color":"aqua"},{"text":"Cần thu đủ 3 Lăng Kính Ký Ức trước khi đặt lên bệ!","color":"yellow"}]
