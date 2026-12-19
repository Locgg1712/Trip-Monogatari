scoreboard players set #w2_mined tm.misc 0
execute if score @s tm.w2_m_gravel matches 1.. run scoreboard players set #w2_mined tm.misc 1
execute if score @s tm.w2_m_magma matches 1.. run scoreboard players set #w2_mined tm.misc 1
execute if score @s tm.w2_m_sand matches 1.. run scoreboard players set #w2_mined tm.misc 1
execute if score #w2_mined tm.misc matches 0 run return 0
scoreboard players set @s tm.w2_m_gravel 0
scoreboard players set @s tm.w2_m_magma 0
scoreboard players set @s tm.w2_m_sand 0
execute unless score #w2_oceans tm.cfg matches 1 run return 0
execute if score @s tm.w2_salvage_cd matches 1.. run return 0
execute unless predicate trip_monogatari:dim/is_overworld run return 0
execute unless predicate trip_monogatari:player/in_water run return 0
execute unless predicate trip_monogatari:mod_wave2/in_ocean run return 0
execute store result score #py tm.misc run data get entity @s Pos[1] 1
execute if score #py tm.misc matches 46.. run return 0
scoreboard players set #scuba_n tm.misc 0
execute if items entity @s armor.head *[minecraft:custom_data~{"trip_monogatari:scuba_set":true}] run scoreboard players add #scuba_n tm.misc 1
execute if items entity @s armor.chest *[minecraft:custom_data~{"trip_monogatari:scuba_set":true}] run scoreboard players add #scuba_n tm.misc 1
execute if items entity @s armor.legs *[minecraft:custom_data~{"trip_monogatari:scuba_set":true}] run scoreboard players add #scuba_n tm.misc 1
execute if items entity @s armor.feet *[minecraft:custom_data~{"trip_monogatari:scuba_set":true}] run scoreboard players add #scuba_n tm.misc 1
execute if score #scuba_n tm.misc matches ..1 run return 0
execute store result score #w2_roll tm.misc run random value 1..100
execute if score #w2_roll tm.misc matches 23.. run return 0
scoreboard players set @s tm.w2_salvage_cd 20
loot spawn ~ ~0.4 ~ loot trip_monogatari:mod_wave2/abyssal_salvage
particle minecraft:bubble_pop ~ ~0.6 ~ 0.35 0.35 0.35 0.05 14
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.8 1.25
tellraw @s [{"text":"⚓ Trục Vớt Đáy Biển: ","color":"#5EEAD4","bold":true},{"text":"Bộ Scuba giúp bạn tìm thấy kho báu chìm!","color":"aqua"}]
