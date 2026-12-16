summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.waystone_node","tm.ws_new"],data:{}}
execute store result entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] data.bx int 1 run data get entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] Pos[0] 1
execute store result entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] data.by int 1 run data get entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] Pos[1] 1
execute store result entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] data.bz int 1 run data get entity @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] Pos[2] 1
tp @n[type=minecraft:marker,tag=tm.ws_new,distance=..0.2] ~0.5 ~0.5 ~0.5
tag @e[type=minecraft:marker,tag=tm.ws_new,distance=..1.0] remove tm.ws_new
