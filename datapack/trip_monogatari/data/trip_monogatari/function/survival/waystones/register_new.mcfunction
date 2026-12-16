data modify storage trip_monogatari:temp ws_save set value {}
execute store result storage trip_monogatari:temp ws_save.pid int 1 run scoreboard players get @s tm.pid
execute store result storage trip_monogatari:temp ws_save.slot int 1 run scoreboard players get #ws_free tm.misc
function trip_monogatari:survival/waystones/save_macro with storage trip_monogatari:temp ws_save
scoreboard players add @s tm.ws_count 1
playsound minecraft:block.beacon.activate master @s ~ ~ ~ 0.8 1.35
execute at @n[type=minecraft:marker,tag=tm.waystone_node,distance=..6] run particle minecraft:portal ~ ~0.9 ~ 0.45 0.55 0.45 0.08 28
advancement grant @s only trip_monogatari:quests/ch1_waystone
scoreboard players set @s tm.hud_alert_cd 3
title @s actionbar [{"text":"✦ Đã kích hoạt Waystone #","color":"aqua","bold":true},{"score":{"name":"#ws_free","objective":"tm.misc"},"color":"gold","bold":true},{"text":" (","color":"gray"},{"score":{"name":"@s","objective":"tm.ws_count"},"color":"green"},{"text":"/16)","color":"gray"}]
