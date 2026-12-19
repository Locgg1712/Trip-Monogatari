function trip_monogatari:whq/combat/check_is_boss
execute if score #is_boss tm.misc matches 0 run effect give @s minecraft:slowness 3 1 true
execute if score #is_boss tm.misc matches 0 run data modify entity @s TicksFrozen set value 160
execute if score #is_boss tm.misc matches 1 run effect give @s minecraft:slowness 1 0 true
particle minecraft:snowflake ~ ~1.0 ~ 0.35 0.45 0.35 0.04 14
playsound minecraft:block.glass.break player @a[distance=..24] ~ ~ ~ 0.5 1.6
