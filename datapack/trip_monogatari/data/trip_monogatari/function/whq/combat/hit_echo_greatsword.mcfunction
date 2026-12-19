function trip_monogatari:whq/combat/check_is_boss
execute if score #is_boss tm.misc matches 0 run damage @s 2.5 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 1 run damage @s 1.25 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
particle minecraft:sonic_boom ~ ~1.0 ~ 0 0 0 0 1
