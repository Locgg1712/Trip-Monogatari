function trip_monogatari:whq/combat/check_is_boss
execute if score #is_boss tm.misc matches 0 run damage @s 2.0 trip_monogatari:rpg_pierce by @p[tag=tm.w1_atk]
execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:glowing 5 0 true
execute if score #is_boss tm.misc matches 1 run damage @s 1.0 trip_monogatari:rpg_pierce by @p[tag=tm.w1_atk]
execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:glowing 3 0 true
particle minecraft:end_rod ~ ~1.0 ~ 0.25 0.25 0.25 0.04 10
