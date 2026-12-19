tag @s add tm.w2_enderman
tag @s add tm.w2_end_nether
data modify entity @s CustomName set value {"text":"Enderman Địa Ngục","color":"#F97316","bold":true}
data modify entity @s DeathLootTable set value "trip_monogatari:entities/mod_wave2/enderman_nether"
data modify entity @s carriedBlockState set value {Name:"minecraft:shroomlight"}
attribute @s minecraft:max_health base set 52.0
data modify entity @s Health set value 52.0f
attribute @s minecraft:attack_damage base set 9.0
effect give @s minecraft:fire_resistance infinite 0 true
