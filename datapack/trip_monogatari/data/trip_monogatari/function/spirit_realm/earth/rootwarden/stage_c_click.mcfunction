execute if score #nid tm.sr_node_id matches 5 run scoreboard players set @s tm.trial_carry 1
execute if score #nid tm.sr_node_id matches 5 run playsound minecraft:block.deepslate.break player @s ~ ~ ~ 0.8 0.85
execute if score #nid tm.sr_node_id matches 5 run title @s actionbar {"text":"🪨 Đang mang Khối Đá Đối Trọng — hãy đặt lên Bệ Cân Bằng!","color":"gold","bold":true}
execute if score #nid tm.sr_node_id matches 5 run return 0
execute unless score @s tm.trial_carry matches 1 run return run tellraw @s [{"text":"[⚖ Bệ Cân Bằng] ","color":"yellow"},{"text":"Hãy chạm vào [Kho Đá Đối Trọng] để nâng 1 khối đá ảo trước!","color":"white"}]
scoreboard players set @s tm.trial_carry 0
kill @n[type=minecraft:interaction,tag=tm.earth_plinth,distance=..4.5]
scoreboard players add @s tm.sr_trial_prog 1
playsound minecraft:block.anvil.place player @s ~ ~ ~ 0.6 0.8
tellraw @s [{"text":"[⚖ Sức Nặng Của Đá] ","color":"green","bold":true},{"text":"Đã cân bằng bệ đá (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/4)!","color":"white"}]
execute if score @s tm.sr_trial_prog matches 4.. run function trip_monogatari:spirit_realm/earth/rootwarden/stage_c_done
