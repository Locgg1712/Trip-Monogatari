# Strictly Nether Lava only — leaves Stellarity Void Fishing in The End 100% untouched!
execute unless predicate trip_monogatari:dim/is_nether run return 0
execute as @e[type=minecraft:fishing_bobber,distance=..28] at @s if block ~ ~ ~ minecraft:lava run function trip_monogatari:fishing/bobber_in_lava
