function trip_monogatari:whq/combat/check_is_boss
execute if score #is_boss tm.misc matches 0 run damage @s 0.75 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:glowing 3 0 true
execute if score #is_boss tm.misc matches 1 run damage @s 0.4 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:glowing 2 0 true
particle minecraft:end_rod ~ ~1.0 ~ 0.25 0.25 0.25 0.02 6
