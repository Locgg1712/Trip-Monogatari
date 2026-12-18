scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog
scoreboard players add #expect tm.misc 1
execute if score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.sr_trial_prog 1
execute if score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:entity.dolphin.splash player @s ~ ~ ~ 0.8 1.2
execute if score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[🌊 Dòng Chảy] ","color":"aqua","bold":true},{"text":"Cửa cống thuận dòng đã mở (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)!","color":"white"}]
execute unless score #nid tm.sr_node_id = #expect tm.misc run scoreboard players set @s tm.sr_trial_prog 0
execute unless score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.trial_fails 1
execute unless score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
execute unless score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[Tideborn Warden] ","color":"red","bold":true},{"text":"Ngược chiều dòng chảy! Hãy mở thuận theo Thượng Nguồn (1) → Hợp Lưu (2) → Hạ Nguồn (3).","color":"yellow"}]
execute unless score #nid tm.sr_node_id = #expect tm.misc run execute if score @s tm.trial_fails matches 2 run function trip_monogatari:spirit_realm/water/tideborn_warden/hint
execute unless score #nid tm.sr_node_id = #expect tm.misc run execute if score @s tm.trial_fails matches 4 run function trip_monogatari:spirit_realm/water/tideborn_warden/hint
execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_a_done
