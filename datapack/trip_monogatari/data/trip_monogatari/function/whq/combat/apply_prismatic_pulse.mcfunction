function trip_monogatari:whq/combat/check_is_boss
execute if score #is_boss tm.misc matches 0 run damage @s 2.0 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:slowness 2 0 true
execute if score #is_boss tm.misc matches 1 run damage @s 1.0 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:slowness 1 0 true
