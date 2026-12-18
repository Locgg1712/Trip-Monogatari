scoreboard players operation #expect tm.misc = @s tm.sr_trial_prog
scoreboard players add #expect tm.misc 1
execute if score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.sr_trial_prog 1
execute if score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:block.deepslate.place player @s ~ ~ ~ 0.9 1.0
execute if score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[🪨 Nền Móng] ","color":"green","bold":true},{"text":"Trụ chịu lực đã ổn định (","color":"white"},{"score":{"name":"@s","objective":"tm.sr_trial_prog"},"color":"green"},{"text":"/4)!","color":"white"}]
execute unless score #nid tm.sr_node_id = #expect tm.misc run scoreboard players set @s tm.sr_trial_prog 0
execute unless score #nid tm.sr_node_id = #expect tm.misc run scoreboard players add @s tm.trial_fails 1
execute unless score #nid tm.sr_node_id = #expect tm.misc run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
execute unless score #nid tm.sr_node_id = #expect tm.misc run tellraw @s [{"text":"[Rootwarden] ","color":"red","bold":true},{"text":"Trụ phía sau bị xê dịch! Hãy gia cố đúng thứ tự chịu lực #1 → #2 → #3 → #4.","color":"yellow"}]
execute unless score #nid tm.sr_node_id = #expect tm.misc run execute if score @s tm.trial_fails matches 2 run function trip_monogatari:spirit_realm/earth/rootwarden/hint
execute unless score #nid tm.sr_node_id = #expect tm.misc run execute if score @s tm.trial_fails matches 4 run function trip_monogatari:spirit_realm/earth/rootwarden/hint
execute if score @s tm.sr_trial_prog matches 4.. run function trip_monogatari:spirit_realm/earth/rootwarden/stage_a_done
