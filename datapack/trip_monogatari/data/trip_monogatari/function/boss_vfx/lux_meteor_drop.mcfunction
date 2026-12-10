summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_meteor","smithed.entity"]}
scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_meteor,distance=..1] tm.vfx_ttl 16
summon minecraft:block_display ~ ~10.0 ~ {Tags:["tm.vfx_meteor_part","smithed.entity"],block_state:{Name:"minecraft:magma_block"},Glowing:1b,brightness:{block:15,sky:15},teleport_duration:2,transformation:{left_rotation:[0.2f,0.2f,0.1f,0.95f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[-0.9f,-0.9f,-0.9f],scale:[1.8f,1.8f,1.8f]}}
