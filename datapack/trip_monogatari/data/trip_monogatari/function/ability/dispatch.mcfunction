scoreboard players set @s tm.used_bending 0
execute if score @s tm.b_fired_t matches 1.. run return 0
scoreboard players set @s tm.b_fired_t 2

# Torn Spirit Map opens native 26.3 Spirit Journal dialog!
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:item":"torn_spirit_map"}] run return run dialog show @s trip_monogatari:spirit_journal

# 12 Hotbar Bending Skill Gems
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_1"}] run return run function trip_monogatari:ability/fire/fire_blast
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_2"}] run return run function trip_monogatari:ability/fire/flame_wave
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"fire_3"}] run return run function trip_monogatari:ability/fire/dragons_breath_start
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_1"}] run return run function trip_monogatari:ability/water/water_whip
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_2"}] run return run function trip_monogatari:ability/water/water_shield
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"water_3"}] run return run function trip_monogatari:ability/water/tidal_push
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_1"}] run return run function trip_monogatari:ability/air/air_shield_start
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_2"}] run return run function trip_monogatari:ability/air/gale_dash
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"air_3"}] run return run function trip_monogatari:ability/air/repelling_gust
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_1"}] run return run function trip_monogatari:ability/earth/stone_wall
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_2"}] run return run function trip_monogatari:ability/earth/seismic_stomp
execute if items entity @s weapon.* minecraft:carrot_on_a_stick[minecraft:custom_data~{"trip_monogatari:bending_skill":"earth_3"}] run return run function trip_monogatari:ability/earth/boulder_shot
