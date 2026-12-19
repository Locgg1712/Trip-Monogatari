execute unless entity @e[type=#trip_monogatari:hostile_mobs,distance=..9] run return 0
scoreboard players operation @s tm.rs_cd = #now tm.misc
scoreboard players add @s tm.rs_cd 240
particle minecraft:sculk_soul ~ ~1.0 ~ 0.45 0.35 0.45 0.02 6 force @s
playsound minecraft:block.sculk_sensor.clicking player @s ~ ~ ~ 0.4 1.15
scoreboard players set @s tm.hud_alert_cd 2
title @s actionbar [{"text":"✦ Echo Awareness: ","color":"#22D3EE","bold":true},{"text":"Cảm nhận quái thù địch trong 9m!","color":"aqua"}]
