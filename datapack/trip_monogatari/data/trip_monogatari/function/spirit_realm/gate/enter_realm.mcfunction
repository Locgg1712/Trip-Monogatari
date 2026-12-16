# Save safe return coordinates in Overworld
execute store result score @s tm.sr_ret_x run data get entity @s Pos[0] 1
execute store result score @s tm.sr_ret_y run data get entity @s Pos[1] 1
execute store result score @s tm.sr_ret_z run data get entity @s Pos[2] 1
particle minecraft:portal ~ ~1 ~ 0.6 0.8 0.6 0.1 32
playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.6 1.2
# Safe arrival into trip_monogatari:spirit_realm with landing platform + Slow Falling
execute if entity @a[limit=1] in trip_monogatari:spirit_realm run tp @s 0.5 110.0 0.5
execute if entity @a[limit=1] in trip_monogatari:spirit_realm run fill -2 108 -2 2 108 2 minecraft:polished_diorite keep
execute if entity @a[limit=1] in trip_monogatari:spirit_realm run fill -2 109 -2 2 112 2 minecraft:air
effect give @s minecraft:slow_falling 6 0 true
