scoreboard players add @s tm.trial_phase 1
execute if score @s tm.trial_phase matches 3.. run scoreboard players set @s tm.trial_phase 0
execute if score @s tm.trial_phase matches 0..1 run scoreboard players add @s tm.trial_bal 5
execute if score @s tm.trial_phase matches 2 run scoreboard players remove @s tm.trial_bal 3
execute if score @s tm.trial_bal matches 40..60 run scoreboard players add @s tm.trial_hold 1
execute unless score @s tm.trial_bal matches 40..60 run scoreboard players set @s tm.trial_hold 0
title @s actionbar [{"text":"🔥 Áp Suất Lò: ","color":"gold","bold":true},{"score":{"name":"@s","objective":"tm.trial_bal"},"color":"yellow"},{"text":"/100 (An Toàn 40-60) | Ổn Định: ","color":"gray"},{"score":{"name":"@s","objective":"tm.trial_hold"},"color":"green","bold":true},{"text":"/12s","color":"green"}]
execute if score @s tm.trial_bal matches 95.. run scoreboard players add @s tm.trial_fails 1
execute if score @s tm.trial_bal matches 95.. run playsound minecraft:block.note_block.bass player @s ~ ~ ~ 0.7 0.7
execute if score @s tm.trial_bal matches 95.. run tellraw @s [{"text":"[Ignis Warden] ","color":"red","bold":true},{"text":"Lò quá tải đã tự xả an toàn! Dùng Van Xả (-12) để giữ nhiệt trong 40–60.","color":"yellow"}]
execute if score @s tm.trial_bal matches 95.. run execute if score @s tm.trial_fails matches 2 run function trip_monogatari:spirit_realm/fire/ignis_warden/hint
execute if score @s tm.trial_bal matches 95.. run execute if score @s tm.trial_fails matches 4 run function trip_monogatari:spirit_realm/fire/ignis_warden/hint
execute if score @s tm.trial_bal matches 95.. run scoreboard players set @s tm.trial_bal 70
execute if score @s tm.trial_bal matches ..5 run scoreboard players set @s tm.trial_bal 35
execute if score @s tm.trial_hold matches 12.. run function trip_monogatari:spirit_realm/fire/ignis_warden/stage_d_done
