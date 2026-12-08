execute store result score #cur_x tm.misc run data get entity @s Pos[0] 1
execute store result score #cur_z tm.misc run data get entity @s Pos[2] 1
scoreboard players operation #min_x tm.misc < #cur_x tm.misc
scoreboard players operation #max_x tm.misc > #cur_x tm.misc
scoreboard players operation #min_z tm.misc < #cur_z tm.misc
scoreboard players operation #max_z tm.misc > #cur_z tm.misc
