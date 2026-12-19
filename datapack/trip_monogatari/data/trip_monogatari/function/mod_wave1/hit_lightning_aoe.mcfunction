function trip_monogatari:whq/combat/check_is_boss
execute if score #is_boss tm.misc matches 0 run damage @s 3.0 trip_monogatari:rpg_proc by @p[tag=tm.w1_atk]
execute if score #is_boss tm.misc matches 1 run damage @s 1.5 trip_monogatari:rpg_proc by @p[tag=tm.w1_atk]
