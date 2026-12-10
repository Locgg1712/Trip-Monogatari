summon minecraft:marker ~ ~1.5 ~ {Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_scythe","smithed.entity"]}
scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_scythe,distance=..1] tm.vfx_ttl 16
execute rotated ~-70 0 run summon minecraft:item_display ~ ~1.5 ~ {Tags:["tm.vfx_scythe_part","smithed.entity"],item:{id:"minecraft:netherite_sword",count:1,components:{"minecraft:item_model":"trip_monogatari:weapon/magiscythe"}},item_display:"fixed",Glowing:1b,brightness:{block:15,sky:15},teleport_duration:2,transformation:{left_rotation:[0.707f,0.0f,0.0f,0.707f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[0.0f,0.0f,3.2f],scale:[2.8f,2.8f,2.8f]}}
execute rotated ~-70 0 as @n[type=minecraft:item_display,tag=tm.vfx_scythe_part,distance=..1] run tp @s ~ ~ ~ ~ 0
