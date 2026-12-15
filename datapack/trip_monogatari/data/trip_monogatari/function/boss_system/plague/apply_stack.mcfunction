# Invoked by Blighted Marrow melee/skills -> increments Datapack Plague stacks (1..5, 12s = 240t expiry)
execute store result score #now tm.misc run time query gametime
execute if score #now tm.misc >= @s tm.plague_exp run scoreboard players set @s tm.plague 0
execute if score @s tm.plague matches ..4 run scoreboard players add @s tm.plague 1
scoreboard players operation @s tm.plague_exp = #now tm.misc
scoreboard players add @s tm.plague_exp 240
scoreboard players set @s tm.hud_alert_cd 2
title @s actionbar [{"text":"☣ Ôn Dịch: ","color":"green","bold":true},{"score":{"name":"@s","objective":"tm.plague"},"color":"red","bold":true},{"text":"/5 (Uống Sữa hoặc đứng Vùng Thanh Tẩy để xóa!)","color":"yellow"}]
