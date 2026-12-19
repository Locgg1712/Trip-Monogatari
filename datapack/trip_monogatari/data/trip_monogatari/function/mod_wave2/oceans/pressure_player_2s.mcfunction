execute unless score #w2_oceans tm.cfg matches 1 run return 0
execute unless predicate trip_monogatari:dim/is_overworld run return 0
execute unless predicate trip_monogatari:player/in_water run return 0
execute unless predicate trip_monogatari:mod_wave2/in_deep_ocean run return 0
execute store result score #py tm.misc run data get entity @s Pos[1] 1
execute if score #py tm.misc matches 46.. run return 0
execute if items entity @s armor.legs *[minecraft:custom_data~{"trip_monogatari:item":"scuba_leggings"}] run return 0
execute if predicate trip_monogatari:mod_wave2/has_conduit run return 0
effect give @s minecraft:mining_fatigue 4 0 true
execute if score @s tm.w2_press_hint_cd matches 1.. run return 0
scoreboard players set @s tm.w2_press_hint_cd 30
playsound minecraft:ambient.underwater.enter player @s ~ ~ ~ 0.45 0.6
tellraw @s [{"text":"🌊 Áp Suất Đáy Biển: ","color":"#38BDF8","bold":true},{"text":"Bạn đang lặn sâu (Y≤45)! Hãy mặc Quần Lặn Áp Suất (Scuba Gear) hoặc bật Conduit để hóa giải Mining Fatigue.","color":"gray"}]
