tag @s add tm.w2_checked
execute store result score #w2_roll tm.misc run random value 1..100
execute if score #w2_roll tm.misc matches 46.. run return 0
execute unless predicate trip_monogatari:dim/is_overworld run return 0
execute if predicate trip_monogatari:mod_wave2/biome_arid run return run function trip_monogatari:mod_wave2/mobs/conv_creeper_desert
execute if predicate trip_monogatari:biome/temp_cold run return run function trip_monogatari:mod_wave2/mobs/conv_creeper_snow
execute if predicate trip_monogatari:mod_wave2/biome_lush run return run function trip_monogatari:mod_wave2/mobs/conv_creeper_jungle
execute store result score #w2_y tm.misc run data get entity @s Pos[1] 1
execute if score #w2_y tm.misc matches ..32 run return run function trip_monogatari:mod_wave2/mobs/conv_creeper_cave
