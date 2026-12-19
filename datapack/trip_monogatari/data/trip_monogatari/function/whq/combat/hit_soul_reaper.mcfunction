function trip_monogatari:whq/combat/check_is_boss
execute if score #is_boss tm.misc matches 0 if score #sr_use tm.misc matches 1 run damage @s 1.5 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 0 if score #sr_use tm.misc matches 2 run damage @s 3.0 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 0 if score #sr_use tm.misc matches 3 run damage @s 4.5 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 1 if score #sr_use tm.misc matches 1 run damage @s 0.75 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 1 if score #sr_use tm.misc matches 2 run damage @s 1.5 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 1 if score #sr_use tm.misc matches 3 run damage @s 2.25 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
particle minecraft:soul ~ ~1.0 ~ 0.3 0.3 0.3 0.02 6
