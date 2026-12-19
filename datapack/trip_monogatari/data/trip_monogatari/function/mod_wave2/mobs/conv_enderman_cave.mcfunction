tag @s add tm.w2_enderman
tag @s add tm.w2_end_cave
data modify entity @s CustomName set value {"text":"Enderman Hư Ảnh Hang Sâu","color":"#2DD4BF","bold":true}
data modify entity @s DeathLootTable set value "trip_monogatari:entities/mod_wave2/enderman_cave"
data modify entity @s carriedBlockState set value {Name:"minecraft:sculk"}
attribute @s minecraft:max_health base set 50.0
data modify entity @s Health set value 50.0f
attribute @s minecraft:attack_damage base set 8.5
