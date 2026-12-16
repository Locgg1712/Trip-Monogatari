# Cleanup orphaned interaction & marker if the Lodestone was broken
execute unless block ~ ~ ~ minecraft:lodestone run kill @e[type=minecraft:interaction,tag=tm.waystone_interact,distance=..1.2]
execute unless block ~ ~ ~ minecraft:lodestone run kill @s
execute unless block ~ ~ ~ minecraft:lodestone run return 0
# Gentle ambient Waystone particle (1 particle/sec, players within 24 blocks)
execute if entity @p[distance=..24] run particle minecraft:enchant ~ ~0.9 ~ 0.35 0.35 0.35 0.05 1 normal @a[distance=..24]
