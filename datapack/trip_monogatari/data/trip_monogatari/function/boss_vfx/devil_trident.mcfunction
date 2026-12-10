summon minecraft:marker ~ ~1.6 ~ {Tags:["tm.marker","tm.vfx_ctrl","tm.vfx_trident","smithed.entity"]}
scoreboard players set @n[type=minecraft:marker,tag=tm.vfx_trident,distance=..1] tm.vfx_ttl 18
execute positioned ^ ^1.7 ^1.2 run summon minecraft:item_display ~ ~ ~ {Tags:["tm.vfx_trident_part","smithed.entity"],item:{id:"minecraft:trident",count:1,components:{"minecraft:item_model":"trip_monogatari:ranged/aegir_trident"}},item_display:"fixed",Glowing:1b,brightness:{block:15,sky:15},teleport_duration:2,transformation:{left_rotation:[0.707f,0.0f,0.0f,0.707f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[0.0f,0.0f,0.0f],scale:[1.7f,1.7f,1.7f]}}
execute positioned ^ ^1.7 ^1.2 as @n[type=minecraft:item_display,tag=tm.vfx_trident_part,distance=..1] run tp @s ~ ~ ~ ~ 0
