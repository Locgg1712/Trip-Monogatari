# Executed at exact integer corner (bx, by, bz) of a confirmed minecraft:lodestone
scoreboard players set #ws_has_node tm.misc 0
execute positioned ~0.5 ~0.5 ~0.5 if entity @e[type=minecraft:marker,tag=tm.waystone_node,distance=..0.4] run scoreboard players set #ws_has_node tm.misc 1
execute if score #ws_has_node tm.misc matches 0 run function trip_monogatari:survival/waystones/spawn_node_aligned
execute positioned ~0.5 ~-0.03 ~0.5 unless entity @e[type=minecraft:interaction,tag=tm.waystone_interact,distance=..0.4] run summon minecraft:interaction ~ ~ ~ {width:1.06f,height:1.06f,response:1b,Tags:["tm.waystone_interact"]}
data modify storage trip_monogatari:temp ws_cur set value {}
execute positioned ~0.5 ~0.5 ~0.5 run data modify storage trip_monogatari:temp ws_cur.bx set from entity @n[type=minecraft:marker,tag=tm.waystone_node,distance=..0.4] data.bx
execute positioned ~0.5 ~0.5 ~0.5 run data modify storage trip_monogatari:temp ws_cur.by set from entity @n[type=minecraft:marker,tag=tm.waystone_node,distance=..0.4] data.by
execute positioned ~0.5 ~0.5 ~0.5 run data modify storage trip_monogatari:temp ws_cur.bz set from entity @n[type=minecraft:marker,tag=tm.waystone_node,distance=..0.4] data.bz
data modify storage trip_monogatari:temp ws_cur.dim set from entity @s Dimension
scoreboard players set #ws_found tm.misc 1
