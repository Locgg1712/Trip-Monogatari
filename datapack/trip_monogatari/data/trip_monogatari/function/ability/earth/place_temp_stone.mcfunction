# ONLY replaces blocks strictly in #trip_monogatari:bending_replaceable! Never containers/portals/redstone!
execute unless block ~ ~ ~ #trip_monogatari:bending_replaceable run return 0
setblock ~ ~ ~ minecraft:deepslate replace
summon minecraft:marker ~ ~ ~ {Tags:["tm.temp_block","smithed.entity"]}
execute as @n[type=minecraft:marker,tag=tm.temp_block] run scoreboard players operation @s tm.temp_ttl = #ttl tm.misc
summon minecraft:block_display ~ ~ ~ {Tags:["tm.temp_vfx","smithed.entity"],block_state:{Name:"minecraft:polished_deepslate"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.02f,1.02f,1.02f]}}
execute as @n[type=minecraft:block_display,tag=tm.temp_vfx] run scoreboard players operation @s tm.temp_ttl = #ttl tm.misc
