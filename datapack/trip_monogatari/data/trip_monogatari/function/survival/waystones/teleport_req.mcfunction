execute unless score @s tm.pid matches 1.. run function trip_monogatari:survival/assign_pid
execute if score @s tm.ws_cd matches 1.. run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0
execute if score @s tm.ws_cd matches 1.. run scoreboard players set @s tm.hud_alert_cd 3
execute if score @s tm.ws_cd matches 1.. run title @s actionbar [{"text":"⏳ Waystone đang hồi chiêu: còn ","color":"yellow"},{"score":{"name":"@s","objective":"tm.ws_cd"},"color":"gold","bold":true},{"text":"s","color":"yellow"}]
execute if score @s tm.ws_cd matches 1.. run return 0
data modify storage trip_monogatari:temp ws_tp_key set value {}
execute store result storage trip_monogatari:temp ws_tp_key.pid int 1 run scoreboard players get @s tm.pid
$data modify storage trip_monogatari:temp ws_tp_key.slot set value $(slot)
function trip_monogatari:survival/waystones/teleport_load with storage trip_monogatari:temp ws_tp_key
