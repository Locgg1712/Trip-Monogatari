# Cleanly despawn all active Datapack Bosses, anchors, rig parts, hitboxes & BossBars (no drops)
execute as @e[type=minecraft:marker,tag=tm.dp_anchor] run tag @s add tm.dp_despawning
execute as @e[type=minecraft:marker,tag=tm.dp_anchor] run function trip_monogatari:dp_boss/handle_anchor_death
kill @e[type=#trip_monogatari:boss_entity_types,tag=tm.dp_boss_core]
kill @e[type=minecraft:item_display,tag=tm.dp_part]
kill @e[type=minecraft:interaction,tag=tm.dp_hitbox]
kill @e[type=minecraft:marker,tag=tm.dp_anchor]
function trip_monogatari:boss_engine/cleanup_boss
