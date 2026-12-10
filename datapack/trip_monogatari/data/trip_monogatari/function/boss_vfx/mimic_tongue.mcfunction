summon minecraft:marker ~ ~0.9 ~ {Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_tongue","smithed.entity"]}
scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_tongue,distance=..1] tm.vfx_ttl 10
execute positioned ^ ^0.9 ^0.5 run summon minecraft:block_display ~ ~ ~ {Tags:["tm.vfx_tongue_part","smithed.entity"],block_state:{Name:"minecraft:crimson_hyphae"},brightness:{block:15,sky:15},transformation:{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[-0.22f,-0.12f,0.0f],scale:[0.44f,0.24f,5.2f]}}
execute positioned ^ ^0.9 ^0.5 as @n[type=minecraft:block_display,tag=tm.vfx_tongue_part,distance=..1] run tp @s ~ ~ ~ ~ 0
