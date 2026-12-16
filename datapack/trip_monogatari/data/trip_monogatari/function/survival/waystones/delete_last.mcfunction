execute unless score @s tm.pid matches 1.. run function trip_monogatari:survival/assign_pid
function trip_monogatari:survival/waystones/recount_slots
execute unless score #ws_last tm.misc matches 1.. run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.7 1.0
execute unless score #ws_last tm.misc matches 1.. run scoreboard players set @s tm.hud_alert_cd 3
execute unless score #ws_last tm.misc matches 1.. run title @s actionbar [{"text":"✖ Chưa có điểm Waystone nào để xóa.","color":"yellow"}]
execute unless score #ws_last tm.misc matches 1.. run return 0
data modify storage trip_monogatari:temp ws_del set value {}
execute store result storage trip_monogatari:temp ws_del.pid int 1 run scoreboard players get @s tm.pid
execute store result storage trip_monogatari:temp ws_del.slot int 1 run scoreboard players get #ws_last tm.misc
function trip_monogatari:survival/waystones/delete_macro with storage trip_monogatari:temp ws_del
scoreboard players remove @s tm.ws_count 1
playsound minecraft:block.grindstone.use player @s ~ ~ ~ 0.6 1.2
scoreboard players set @s tm.hud_alert_cd 3
title @s actionbar [{"text":"🗑 Đã xóa Waystone #","color":"gold"},{"score":{"name":"#ws_last","objective":"tm.misc"},"color":"red","bold":true}]
