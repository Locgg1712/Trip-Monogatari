execute unless dimension trip_monogatari:spirit_realm run return run tellraw @s {"text":"Chỉ có thể trở về từ Linh Giới.","color":"yellow"}
execute store result storage trip_monogatari:sr_ret x int 1 run scoreboard players get @s tm.sr_ret_x
execute store result storage trip_monogatari:sr_ret y int 1 run scoreboard players get @s tm.sr_ret_y
execute store result storage trip_monogatari:sr_ret z int 1 run scoreboard players get @s tm.sr_ret_z
execute if score @s tm.sr_ret_y matches 1.. run return run function trip_monogatari:spirit_realm/gate/return_macro with storage trip_monogatari:sr_ret
execute if entity @a[limit=1] in minecraft:overworld run tp @s 0.5 100.0 0.5
effect give @s minecraft:slow_falling 6 0 true
playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.6 1.0
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn đã trở về Overworld an toàn.","color":"green"}]
