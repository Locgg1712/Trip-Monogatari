# Watchdog cleanup if no Ender Dragon is alive in The End
execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run function trip_monogatari:dragon_addon/cleanup
execute unless entity @e[type=minecraft:ender_dragon,distance=0..300] run return 0
# Require at least 1 survival player within 120 blocks of the Ender Dragon
execute as @n[type=minecraft:ender_dragon] at @s if entity @a[gamemode=survival,distance=..120] run function trip_monogatari:dragon_addon/dragon_tick
