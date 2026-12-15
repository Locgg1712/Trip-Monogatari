execute unless score @s tm.pid matches 1.. run function trip_monogatari:survival/assign_pid
$scoreboard players set #req_slot tm.misc $(slot)
execute unless score @s tm.ws_count >= #req_slot tm.misc run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0
execute unless score @s tm.ws_count >= #req_slot tm.misc run tellraw @s [{"text":"[Waystone] ","color":"red"},{"text":"Ô Waystone này chưa được lưu!","color":"yellow"}]
execute unless score @s tm.ws_count >= #req_slot tm.misc run return 0
# Cooldown check (45s = 900 ticks)
execute store result score #now tm.misc run time query gametime
scoreboard players operation #rem tm.misc = @s tm.ws_cd
scoreboard players operation #rem tm.misc -= #now tm.misc
execute if score #rem tm.misc matches 1.. run scoreboard players add #rem tm.misc 19
scoreboard players set #c20 tm.misc 20
execute if score #rem tm.misc matches 1.. run scoreboard players operation #rem tm.misc /= #c20 tm.misc
execute if score #rem tm.misc matches 1.. run tellraw @s [{"text":"[Waystone] ","color":"red"},{"text":"Đang hồi chiêu dịch chuyển: còn ","color":"yellow"},{"score":{"name":"#rem","objective":"tm.misc"},"color":"gold"},{"text":" giây.","color":"yellow"}]
execute if score #rem tm.misc matches 1.. run return 0
data modify storage trip_monogatari:temp ws_tp_key set value {}
execute store result storage trip_monogatari:temp ws_tp_key.pid int 1 run scoreboard players get @s tm.pid
$data modify storage trip_monogatari:temp ws_tp_key.slot set value $(slot)
function trip_monogatari:survival/waystones/teleport_load with storage trip_monogatari:temp ws_tp_key
scoreboard players operation @s tm.ws_cd = #now tm.misc
scoreboard players add @s tm.ws_cd 900
