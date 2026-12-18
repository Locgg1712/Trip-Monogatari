execute if score #nid tm.sr_node_id = @s tm.trial_sub run scoreboard players set @s tm.trial_carry 1
execute if score #nid tm.sr_node_id = @s tm.trial_sub run playsound minecraft:block.beacon.activate player @s ~ ~ ~ 0.7 1.3
execute if score #nid tm.sr_node_id = @s tm.trial_sub run title @s actionbar {"text":"✦ Trụ Gia Cố Đã Khóa — Vững Vàng Qua Đợt Địa Chấn!","color":"green","bold":true}
