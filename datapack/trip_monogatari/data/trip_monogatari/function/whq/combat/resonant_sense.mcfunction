execute unless entity @e[type=#trip_monogatari:hostile_mobs,distance=..13.5] run return 0
scoreboard players operation @s tm.rs_cd = #now tm.misc
scoreboard players add @s tm.rs_cd 160
execute at @n[type=#trip_monogatari:hostile_mobs,distance=..13.5] run particle minecraft:sculk_soul ~ ~1.2 ~ 0.35 0.45 0.35 0.02 8 force
playsound minecraft:block.sculk_sensor.clicking player @s ~ ~ ~ 0.55 1.35
scoreboard players set @s tm.hud_alert_cd 2
title @s actionbar [{"text":"✦ Resonant Sense: ","color":"#22D3EE","bold":true},{"text":"Phát hiện rung động quái vật gần đây!","color":"aqua"}]
