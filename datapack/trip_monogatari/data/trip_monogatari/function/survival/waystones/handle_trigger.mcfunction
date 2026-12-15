execute unless score #waystones tm.cfg matches 1 run tellraw @s [{"text":"[Waystone] ","color":"red"},{"text":"Hệ thống Waystone đang tắt.","color":"gray"}]
execute unless score #waystones tm.cfg matches 1 run scoreboard players set @s tm_waystone 0
execute unless score #waystones tm.cfg matches 1 run scoreboard players enable @s tm_waystone
execute unless score #waystones tm.cfg matches 1 run return 0
execute if score @s tm_waystone matches 100 at @s run function trip_monogatari:survival/waystones/try_save_near_lodestone
execute if score @s tm_waystone matches 200 run function trip_monogatari:survival/waystones/list_saved
execute if score @s tm_waystone matches 300 run function trip_monogatari:survival/waystones/delete_last
execute if score @s tm_waystone matches 999 run dialog show @s trip_monogatari:waystones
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
