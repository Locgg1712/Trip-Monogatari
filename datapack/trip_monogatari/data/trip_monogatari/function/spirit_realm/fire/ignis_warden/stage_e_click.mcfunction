scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog
scoreboard players add #expect tm.misc 1
execute if score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.sr_trial_prog 1
execute if score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:block.bell.use player @s ~ ~ ~ 0.8 1.25
execute if score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[🔥 Ngọn Lửa Cuối] ","color":"gold","bold":true},{"text":"Đã hộ tống qua trạm (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/3)!","color":"white"}]
execute if score @s tm.sr_trial_prog matches 3.. run function trip_monogatari:spirit_realm/fire/ignis_warden/confirm
