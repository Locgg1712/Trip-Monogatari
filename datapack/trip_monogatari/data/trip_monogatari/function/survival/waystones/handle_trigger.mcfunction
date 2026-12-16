execute unless score #waystones tm.cfg matches 1 run title @s actionbar [{"text":"✖ Hệ thống Waystone đang tắt.","color":"red"}]
execute unless score #waystones tm.cfg matches 1 run scoreboard players set @s tm_waystone 0
execute unless score #waystones tm.cfg matches 1 run scoreboard players enable @s tm_waystone
execute unless score #waystones tm.cfg matches 1 run return 0
# Strict physical proximity guard: MUST stand near an active physical Lodestone Waystone (<= 5.5 blocks)
scoreboard players set #ws_near tm.misc 0
execute at @s if entity @e[type=minecraft:marker,tag=tm.waystone_node,distance=..5.5] at @n[type=minecraft:marker,tag=tm.waystone_node,distance=..5.5] if block ~ ~ ~ minecraft:lodestone run scoreboard players set #ws_near tm.misc 1
execute if score #ws_near tm.misc matches 0 run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0
execute if score #ws_near tm.misc matches 0 run scoreboard players set @s tm.hud_alert_cd 3
execute if score #ws_near tm.misc matches 0 run title @s actionbar [{"text":"✖ Chỉ dùng được khi đứng cạnh khối Lodestone (Waystone) đã kích hoạt!","color":"red"}]
execute if score #ws_near tm.misc matches 0 run tellraw @s [{"text":"[Waystone] ","color":"red","bold":true},{"text":"Không thể dịch chuyển từ xa! Hãy tới gần và chuột phải trực tiếp vào một khối ","color":"yellow"},{"text":"Lodestone (Waystone)","color":"aqua","bold":true},{"text":" trong thế giới.","color":"yellow"}]
execute if score #ws_near tm.misc matches 0 run scoreboard players set @s tm_waystone 0
execute if score #ws_near tm.misc matches 0 run scoreboard players enable @s tm_waystone
execute if score #ws_near tm.misc matches 0 run return 0
execute if score @s tm_waystone matches 300 run function trip_monogatari:survival/waystones/delete_last
execute if score @s tm_waystone matches 1 run function trip_monogatari:survival/waystones/teleport_req {slot:1}
execute if score @s tm_waystone matches 2 run function trip_monogatari:survival/waystones/teleport_req {slot:2}
execute if score @s tm_waystone matches 3 run function trip_monogatari:survival/waystones/teleport_req {slot:3}
execute if score @s tm_waystone matches 4 run function trip_monogatari:survival/waystones/teleport_req {slot:4}
execute if score @s tm_waystone matches 5 run function trip_monogatari:survival/waystones/teleport_req {slot:5}
execute if score @s tm_waystone matches 6 run function trip_monogatari:survival/waystones/teleport_req {slot:6}
execute if score @s tm_waystone matches 7 run function trip_monogatari:survival/waystones/teleport_req {slot:7}
execute if score @s tm_waystone matches 8 run function trip_monogatari:survival/waystones/teleport_req {slot:8}
execute if score @s tm_waystone matches 9 run function trip_monogatari:survival/waystones/teleport_req {slot:9}
execute if score @s tm_waystone matches 10 run function trip_monogatari:survival/waystones/teleport_req {slot:10}
execute if score @s tm_waystone matches 11 run function trip_monogatari:survival/waystones/teleport_req {slot:11}
execute if score @s tm_waystone matches 12 run function trip_monogatari:survival/waystones/teleport_req {slot:12}
execute if score @s tm_waystone matches 13 run function trip_monogatari:survival/waystones/teleport_req {slot:13}
execute if score @s tm_waystone matches 14 run function trip_monogatari:survival/waystones/teleport_req {slot:14}
execute if score @s tm_waystone matches 15 run function trip_monogatari:survival/waystones/teleport_req {slot:15}
execute if score @s tm_waystone matches 16 run function trip_monogatari:survival/waystones/teleport_req {slot:16}
scoreboard players set @s tm_waystone 0
scoreboard players enable @s tm_waystone
