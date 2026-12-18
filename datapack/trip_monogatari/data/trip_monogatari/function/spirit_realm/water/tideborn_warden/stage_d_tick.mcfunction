scoreboard players add @s tm.trial_phase 1
execute if score @s tm.trial_phase matches 3.. run scoreboard players set @s tm.trial_phase 0
execute if score @s tm.trial_phase matches 0..1 run scoreboard players remove @s tm.trial_bal 4
execute if score @s tm.trial_phase matches 2 run scoreboard players add @s tm.trial_bal 3
execute if score @s tm.trial_bal matches 40..60 run scoreboard players add @s tm.trial_hold 1
execute unless score @s tm.trial_bal matches 40..60 run scoreboard players set @s tm.trial_hold 0
title @s actionbar [{"text":"🌊 Mực Hồ Chứa: ","color":"aqua","bold":true},{"score":{"name":"@s","objective":"tm.trial_bal"},"color":"white"},{"text":"/100 (An Toàn 40-60) | Cân Bằng: ","color":"gray"},{"score":{"name":"@s","objective":"tm.trial_hold"},"color":"green","bold":true},{"text":"/10s","color":"green"}]
execute if score @s tm.trial_bal matches ..5 run scoreboard players set @s tm.trial_bal 30
execute if score @s tm.trial_bal matches 95.. run scoreboard players set @s tm.trial_bal 70
execute if score @s tm.trial_hold matches 10.. run function trip_monogatari:spirit_realm/water/tideborn_warden/stage_d_done
