scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog
scoreboard players add #expect tm.misc 1
execute if score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.sr_trial_prog 1
execute if score #nid tm.sr_node_id = #expect tm.misc run effect give @s minecraft:levitation 1 2 true
execute if score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:entity.breeze.jump player @s ~ ~ ~ 0.8 1.25
execute if score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[☁ Con Đường Vô Hình] ","color":"aqua","bold":true},{"text":"Luồng khí nâng bước! (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/4)","color":"white"}]
execute if score @s tm.sr_trial_prog matches 4.. run function trip_monogatari:spirit_realm/air/gale_sentinel/stage_b_done
