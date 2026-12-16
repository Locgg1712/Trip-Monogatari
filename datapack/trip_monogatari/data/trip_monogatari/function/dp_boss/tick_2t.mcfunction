# 2-tick DP Boss Rig, Hitbox, Telegraph Countdown & Orphan Watchdog
execute as @e[type=minecraft:marker,tag=tm.dp_anchor] at @s run function trip_monogatari:dp_boss/sync_anchor
execute as @e[type=#trip_monogatari:boss_entity_types,tag=tm.dp_boss_core] at @s run function trip_monogatari:dp_boss/sync_core
# Belt-and-suspenders orphan watchdog (only iterates when DP parts exist)
execute as @e[type=minecraft:item_display,tag=tm.dp_part] at @s run function trip_monogatari:dp_boss/watchdog_part
execute as @e[type=minecraft:interaction,tag=tm.dp_hitbox] at @s run function trip_monogatari:dp_boss/watchdog_part
