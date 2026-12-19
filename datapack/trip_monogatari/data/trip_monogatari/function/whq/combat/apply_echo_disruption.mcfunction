function trip_monogatari:whq/combat/check_is_boss
execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:slowness 2 0 true
execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:slowness 1 0 true
particle minecraft:sculk_charge_pop ~ ~1 ~ 0.3 0.3 0.3 0.05 8
