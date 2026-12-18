execute if score #nid tm.sr_node_id matches 1..2 run playsound minecraft:block.stone.place player @s ~ ~ ~ 0.7 1.3
execute if score #nid tm.sr_node_id matches 1..2 run title @s actionbar {"text":"🛡 Đang trú ẩn an toàn — chờ đợt phun qua!","color":"green"}
execute if score #nid tm.sr_node_id matches 3 run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_a_done
