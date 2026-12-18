scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog
scoreboard players add #expect tm.misc 1
execute if score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.sr_trial_prog 1
execute if score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:item.flintandsteel.use player @s ~ ~ ~ 0.9 1.2
execute if score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[🔥 Ba Lò Hỏa] ","color":"gold","bold":true},{"text":"Đã thắp đúng thứ tự (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)!","color":"white"}]
execute unless score #nid tm.sr_node_id = #expect tm.misc run scoreboard players set @s tm.sr_trial_prog 0
execute unless score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.trial_fails 1
execute unless score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
execute unless score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[Ignis Warden] ","color":"red","bold":true},{"text":"Sai thứ tự phù điêu (Ấm Áp → Rèn Luyện → Tái Sinh)! Đã đặt lại 3 lò hỏa.","color":"yellow"}]
execute unless score #nid tm.sr_node_id = #expect tm.misc run execute if score @s tm.trial_fails matches 2 run function trip_monogatari:spirit_realm/fire/ignis_warden/hint
execute unless score #nid tm.sr_node_id = #expect tm.misc run execute if score @s tm.trial_fails matches 4 run function trip_monogatari:spirit_realm/fire/ignis_warden/hint
execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_c_done
