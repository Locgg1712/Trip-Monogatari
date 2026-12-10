# Runs 1t only when angler is in The Nether holding a Lava Fishing Rod (leaves Stellarity End Void Fishing untouched!)
execute as @e[type=minecraft:fishing_bobber,distance=..32,tag=!tm.lava_bobber] at @s if block ~ ~ ~ minecraft:lava run function trip_monogatari:fishing/lava_node/start
execute as @e[type=minecraft:fishing_bobber,distance=..32,tag=!tm.lava_bobber] at @s if block ~ ~-0.35 ~ minecraft:lava run function trip_monogatari:fishing/lava_node/start
execute as @e[type=minecraft:fishing_bobber,distance=..32,tag=tm.lava_bobber] run data merge entity @s {Invulnerable:1b,Fire:0s,NoGravity:1b}
