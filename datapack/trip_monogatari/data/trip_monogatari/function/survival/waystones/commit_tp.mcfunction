execute at @s run particle minecraft:portal ~ ~1 ~ 0.4 0.7 0.4 0.1 25
tp @s ~0.5 ~ ~0.5
execute at @s run playsound minecraft:entity.enderman.teleport master @s ~ ~ ~ 0.9 1.0
execute at @s run particle minecraft:portal ~ ~1 ~ 0.4 0.7 0.4 0.1 30
scoreboard players set @s tm.ws_cd 45
scoreboard players set #ws_landed tm.misc 1
scoreboard players set @s tm.hud_alert_cd 3
title @s actionbar [{"text":"✦ Dịch chuyển Waystone thành công! ","color":"aqua","bold":true},{"text":"(Hồi chiêu 45s)","color":"gray"}]
