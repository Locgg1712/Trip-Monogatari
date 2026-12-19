tag @s add tm.w2_enderman
tag @s add tm.w2_end_desert
data modify entity @s CustomName set value {"text":"Enderman Bão Cát","color":"#F59E0B","bold":true}
data modify entity @s DeathLootTable set value "trip_monogatari:entities/mod_wave2/enderman_desert"
data modify entity @s carriedBlockState set value {Name:"minecraft:chiseled_sandstone"}
attribute @s minecraft:max_health base set 46.0
data modify entity @s Health set value 46.0f
attribute @s minecraft:attack_damage base set 8.0
