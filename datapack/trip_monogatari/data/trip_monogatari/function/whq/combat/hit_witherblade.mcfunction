function trip_monogatari:whq/combat/check_is_boss
execute if score #is_boss tm.misc matches 0 run damage @s 1.0 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 0 unless data entity @s active_effects[{id:"minecraft:weakness"}] run effect give @s minecraft:weakness 3 0 true
execute if score #is_boss tm.misc matches 1 run damage @s 0.5 trip_monogatari:rpg_proc by @p[tag=tm.atk_tmp]
execute if score #is_boss tm.misc matches 1 unless data entity @s active_effects[{id:"minecraft:weakness"}] run effect give @s minecraft:weakness 1 0 true
particle minecraft:smoke ~ ~1.0 ~ 0.3 0.3 0.3 0.02 8
