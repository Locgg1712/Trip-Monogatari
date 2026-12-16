# Anchor Watchdog: sync to Boss Core or trigger exact-location death & cleanup (multi-boss safe)
scoreboard players operation #a_uid tm.boss_uid = @s tm.boss_uid
scoreboard players set #a_alive tm.misc 0
execute as @e[type=#trip_monogatari:boss_entity_types,tag=tm.dp_boss_core,distance=..32] if score @s tm.boss_uid = #a_uid tm.boss_uid run scoreboard players set #a_alive tm.misc 1
tag @s add tm.dp_this_anchor
execute if score #a_alive tm.misc matches 1 as @e[type=#trip_monogatari:boss_entity_types,tag=tm.dp_boss_core,distance=..32] if score @s tm.boss_uid = #a_uid tm.boss_uid at @s run tp @n[type=minecraft:marker,tag=tm.dp_this_anchor,distance=..32] ~ ~ ~ ~ 0
tag @s remove tm.dp_this_anchor
execute if score #a_alive tm.misc matches 0 run function trip_monogatari:dp_boss/handle_anchor_death
