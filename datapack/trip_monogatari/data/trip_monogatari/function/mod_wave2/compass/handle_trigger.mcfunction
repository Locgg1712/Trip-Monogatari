scoreboard players operation #c_id tm.misc = @s tm_compass
scoreboard players set @s tm_compass 0
scoreboard players enable @s tm_compass
scoreboard players set #has_comp tm.misc 0
execute if items entity @s weapon.mainhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:item":"natures_compass"}] run scoreboard players set #has_comp tm.misc 1
execute if items entity @s weapon.offhand minecraft:flint[minecraft:custom_data~{"trip_monogatari:item":"natures_compass"}] run scoreboard players set #has_comp tm.misc 1
execute if score #has_comp tm.misc matches 0 run return run tellraw @s [{"text":"🧭 La Bàn: ","color":"#4ADE80","bold":true},{"text":"Bạn cần cầm La Bàn Thiên Nhiên trên tay chính hoặc tay phụ!","color":"red"}]
execute if score @s tm.w2_comp_cd matches 1.. run return run tellraw @s [{"text":"🧭 La Bàn: ","color":"#4ADE80","bold":true},{"text":"Đang hồi chiêu (còn ","color":"yellow"},{"score":{"name":"@s","objective":"tm.w2_comp_cd"},"color":"gold"},{"text":"s).","color":"yellow"}]
execute if score #c_id tm.misc matches 1..12 unless predicate trip_monogatari:dim/is_overworld run return run tellraw @s [{"text":"🧭 La Bàn: ","color":"#4ADE80","bold":true},{"text":"Quần xã này nằm ở Overworld — hãy quay về Overworld để dò!","color":"red"}]
execute if score #c_id tm.misc matches 13..16 unless predicate trip_monogatari:dim/is_nether run return run tellraw @s [{"text":"🧭 La Bàn: ","color":"#4ADE80","bold":true},{"text":"Quần xã này nằm ở The Nether — hãy vào Nether để dò!","color":"red"}]
execute if score #c_id tm.misc matches 1 run return run function trip_monogatari:mod_wave2/compass/loc_1
execute if score #c_id tm.misc matches 2 run return run function trip_monogatari:mod_wave2/compass/loc_2
execute if score #c_id tm.misc matches 3 run return run function trip_monogatari:mod_wave2/compass/loc_3
execute if score #c_id tm.misc matches 4 run return run function trip_monogatari:mod_wave2/compass/loc_4
execute if score #c_id tm.misc matches 5 run return run function trip_monogatari:mod_wave2/compass/loc_5
execute if score #c_id tm.misc matches 6 run return run function trip_monogatari:mod_wave2/compass/loc_6
execute if score #c_id tm.misc matches 7 run return run function trip_monogatari:mod_wave2/compass/loc_7
execute if score #c_id tm.misc matches 8 run return run function trip_monogatari:mod_wave2/compass/loc_8
execute if score #c_id tm.misc matches 9 run return run function trip_monogatari:mod_wave2/compass/loc_9
execute if score #c_id tm.misc matches 10 run return run function trip_monogatari:mod_wave2/compass/loc_10
execute if score #c_id tm.misc matches 11 run return run function trip_monogatari:mod_wave2/compass/loc_11
execute if score #c_id tm.misc matches 12 run return run function trip_monogatari:mod_wave2/compass/loc_12
execute if score #c_id tm.misc matches 13 run return run function trip_monogatari:mod_wave2/compass/loc_13
execute if score #c_id tm.misc matches 14 run return run function trip_monogatari:mod_wave2/compass/loc_14
execute if score #c_id tm.misc matches 15 run return run function trip_monogatari:mod_wave2/compass/loc_15
execute if score #c_id tm.misc matches 16 run return run function trip_monogatari:mod_wave2/compass/loc_16
