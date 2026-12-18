# Only tick Spirit/Sentinel rigs when a player is within 48 blocks (0 idle MSPT)
execute as @e[type=minecraft:marker,tag=tm.se_root] at @s if entity @p[distance=..48] run function trip_monogatari:spirit_realm/entities/tick_one
