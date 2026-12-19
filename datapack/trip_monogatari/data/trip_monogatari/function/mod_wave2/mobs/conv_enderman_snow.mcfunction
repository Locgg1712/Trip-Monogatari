tag @s add tm.w2_enderman
tag @s add tm.w2_end_snow
data modify entity @s CustomName set value {"text":"Enderman Băng Giá","color":"#67E8F9","bold":true}
data modify entity @s DeathLootTable set value "trip_monogatari:entities/mod_wave2/enderman_snow"
data modify entity @s carriedBlockState set value {Name:"minecraft:blue_ice"}
attribute @s minecraft:max_health base set 48.0
data modify entity @s Health set value 48.0f
attribute @s minecraft:attack_damage base set 8.0
