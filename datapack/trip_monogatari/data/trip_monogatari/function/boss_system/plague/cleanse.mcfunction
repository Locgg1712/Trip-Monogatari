advancement revoke @s only trip_monogatari:event/milk_cleanse_plague
execute unless score @s tm.plague matches 1.. run return 0
scoreboard players set @s tm.plague 0
effect clear @s minecraft:poison
effect clear @s minecraft:wither
effect clear @s minecraft:weakness
particle minecraft:end_rod ~ ~1.0 ~ 0.4 0.6 0.4 0.05 18
playsound minecraft:block.beacon.power_select player @s ~ ~ ~ 0.7 1.5
title @s actionbar [{"text":"✦ Đã thanh tẩy toàn bộ tầng Ôn Dịch!","color":"green","bold":true}]
scoreboard players set @s tm.hud_alert_cd 2
