tag @s add tm.w2_creeper
tag @s add tm.w2_cr_desert
data modify entity @s CustomName set value {"text":"Creeper Sa Mạc","color":"#EAB308","bold":true}
data modify entity @s ExplosionRadius set value 2b
data modify entity @s DeathLootTable set value "trip_monogatari:entities/mod_wave2/creeper_desert"
attribute @s minecraft:max_health base set 24.0
data modify entity @s Health set value 24.0f
attribute @s minecraft:movement_speed modifier add trip_monogatari:w2_spd 0.10 add_multiplied_base
