execute unless predicate trip_monogatari:player/in_water run return 0
scoreboard players set #scuba_n tm.misc 0
execute if items entity @s armor.head *[minecraft:custom_data~{"trip_monogatari:scuba_set":true}] run scoreboard players add #scuba_n tm.misc 1
execute if items entity @s armor.chest *[minecraft:custom_data~{"trip_monogatari:scuba_set":true}] run scoreboard players add #scuba_n tm.misc 1
execute if items entity @s armor.legs *[minecraft:custom_data~{"trip_monogatari:scuba_set":true}] run scoreboard players add #scuba_n tm.misc 1
execute if items entity @s armor.feet *[minecraft:custom_data~{"trip_monogatari:scuba_set":true}] run scoreboard players add #scuba_n tm.misc 1
execute if score #scuba_n tm.misc matches 0 run return 0
execute if items entity @s armor.head *[minecraft:custom_data~{"trip_monogatari:item":"scuba_helmet"}] run effect give @s minecraft:night_vision 15 0 true
execute if items entity @s armor.chest *[minecraft:custom_data~{"trip_monogatari:item":"scuba_chestplate"}] run effect give @s minecraft:water_breathing 4 0 true
execute if items entity @s armor.chest *[minecraft:custom_data~{"trip_monogatari:item":"scuba_chestplate"}] run effect give @s minecraft:haste 4 0 true
execute if score #scuba_n tm.misc matches 4 run effect give @s minecraft:dolphins_grace 4 0 true
execute if score #scuba_n tm.misc matches 4 run effect give @s minecraft:haste 4 1 true
execute if score #scuba_n tm.misc matches 4 run particle minecraft:bubble ~ ~1.2 ~ 0.35 0.35 0.35 0.05 5
