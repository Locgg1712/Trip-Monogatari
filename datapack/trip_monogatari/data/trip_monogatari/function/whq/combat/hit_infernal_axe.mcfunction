function trip_monogatari:whq/combat/check_is_boss
scoreboard players set #cur_fire tm.misc 0
execute store result score #cur_fire tm.misc run data get entity @s Fire 1
execute if score #is_boss tm.misc matches 0 if score #cur_fire tm.misc matches ..59 run data modify entity @s Fire set value 60s
execute if score #is_boss tm.misc matches 1 if score #cur_fire tm.misc matches ..29 run data modify entity @s Fire set value 30s
particle minecraft:flame ~ ~1.0 ~ 0.3 0.3 0.3 0.03 10
