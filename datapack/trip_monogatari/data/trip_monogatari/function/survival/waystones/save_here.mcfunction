execute unless score @s tm.pid matches 1.. run function trip_monogatari:survival/assign_pid
execute if score @s tm.ws_count matches 16.. run playsound minecraft:entity.villager.no player @s ~ ~ ~ 0.8 1.0
execute if score @s tm.ws_count matches 16.. run tellraw @s [{"text":"[Waystone] ","color":"red"},{"text":"Bạn đã đạt giới hạn tối đa 16 Waystone! Hãy xóa bớt điểm cuối trong menu Waystone. ","color":"yellow"}]
execute if score @s tm.ws_count matches 16.. run return 0
scoreboard players add @s tm.ws_count 1
data modify storage trip_monogatari:temp ws_save set value {}
execute store result storage trip_monogatari:temp ws_save.pid int 1 run scoreboard players get @s tm.pid
execute store result storage trip_monogatari:temp ws_save.slot int 1 run scoreboard players get @s tm.ws_count
execute store result storage trip_monogatari:temp ws_save.x int 1 run data get entity @s Pos[0] 1
execute store result storage trip_monogatari:temp ws_save.y int 1 run data get entity @s Pos[1] 1
execute store result storage trip_monogatari:temp ws_save.z int 1 run data get entity @s Pos[2] 1
data modify storage trip_monogatari:temp ws_save.dim set from entity @s Dimension
function trip_monogatari:survival/waystones/save_macro with storage trip_monogatari:temp ws_save
playsound minecraft:block.beacon.activate master @s ~ ~ ~ 0.8 1.35
particle minecraft:portal ~ ~1 ~ 0.4 0.6 0.4 0.1 25
tellraw @s [{"text":"[Waystone] ","color":"aqua","bold":true},{"text":"Đã lưu điểm Waystone #","color":"green"},{"score":{"name":"@s","objective":"tm.ws_count"},"color":"gold","bold":true},{"text":"! Mở menu bằng ","color":"green"},{"text":"/trigger tm_waystone set 999","color":"aqua","underlined":true,"click_event":{"action":"run_command","command":"/trigger tm_waystone set 999"}}]
