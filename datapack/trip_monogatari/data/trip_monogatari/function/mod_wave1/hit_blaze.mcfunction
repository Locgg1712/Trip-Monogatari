function trip_monogatari:whq/combat/check_is_boss
scoreboard players set #cf tm.misc 0
execute store result score #cf tm.misc run data get entity @s Fire 1
execute if score #is_boss tm.misc matches 0 if score #cf tm.misc matches ..79 run data modify entity @s Fire set value 80s
execute if score #is_boss tm.misc matches 0 run damage @s 1.5 trip_monogatari:rpg_proc by @p[tag=tm.w1_atk]
execute if score #is_boss tm.misc matches 1 if score #cf tm.misc matches ..39 run data modify entity @s Fire set value 40s
execute if score #is_boss tm.misc matches 1 run damage @s 0.75 trip_monogatari:rpg_proc by @p[tag=tm.w1_atk]
particle minecraft:flame ~ ~1.0 ~ 0.35 0.45 0.35 0.05 14
