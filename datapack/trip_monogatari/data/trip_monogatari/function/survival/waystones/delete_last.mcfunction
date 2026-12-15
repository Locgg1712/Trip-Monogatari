execute unless score @s tm.ws_count matches 1.. run tellraw @s [{"text":"[Waystone] ","color":"yellow"},{"text":"Chưa có điểm Waystone nào để xóa.","color":"gray"}]
execute unless score @s tm.ws_count matches 1.. run return 0
data modify storage trip_monogatari:temp ws_del set value {}
execute store result storage trip_monogatari:temp ws_del.pid int 1 run scoreboard players get @s tm.pid
execute store result storage trip_monogatari:temp ws_del.slot int 1 run scoreboard players get @s tm.ws_count
function trip_monogatari:survival/waystones/delete_macro with storage trip_monogatari:temp ws_del
tellraw @s [{"text":"[Waystone] ","color":"gold"},{"text":"Đã xóa Waystone #","color":"yellow"},{"score":{"name":"@s","objective":"tm.ws_count"},"color":"red"}]
scoreboard players remove @s tm.ws_count 1
