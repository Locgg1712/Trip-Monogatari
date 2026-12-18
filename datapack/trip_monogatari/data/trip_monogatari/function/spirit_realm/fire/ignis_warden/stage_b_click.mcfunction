execute if score #nid tm.sr_node_id matches 4..5 run kill @n[type=minecraft:interaction,tag=tm.fire_decoy,distance=..4.5]
execute if score #nid tm.sr_node_id matches 4..5 run scoreboard players add @s tm.trial_fails 1
execute if score #nid tm.sr_node_id matches 4..5 run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
execute if score #nid tm.sr_node_id matches 4..5 run tellraw @s [{"text":"[Ignis Warden] ","color":"red","bold":true},{"text":"Đó là lõi lửa bất ổn! Quan sát ánh lửa vàng dịu thay vì khói đen hỗn loạn.","color":"yellow"}]
execute if score #nid tm.sr_node_id matches 4..5 run execute if score @s tm.trial_fails matches 2 run function trip_monogatari:spirit_realm/fire/ignis_warden/hint
execute if score #nid tm.sr_node_id matches 4..5 run execute if score @s tm.trial_fails matches 4 run function trip_monogatari:spirit_realm/fire/ignis_warden/hint
execute if score #nid tm.sr_node_id matches 4..5 run return 0
kill @n[type=minecraft:interaction,tag=tm.fire_real,distance=..4.5]
scoreboard players add @s tm.sr_trial_prog 1
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.9 1.3
particle minecraft:flame ~ ~1.2 ~ 0.4 0.5 0.4 0.04 16
tellraw @s [{"text":"[✦ Lõi Thật] ","color":"gold","bold":true},{"text":"Đã đặt lên bệ! (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)","color":"white"}]
execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_b_done
