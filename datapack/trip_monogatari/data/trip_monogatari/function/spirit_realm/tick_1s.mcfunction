# Four Elements V3.0 — Spirit Realm 1-second loop (Zero idle TPS when no players nearby)
scoreboard players enable @a tm_spirit
execute as @a[scores={tm_spirit=1..}] at @s run function trip_monogatari:spirit_realm/trigger_menu
execute as @e[type=minecraft:marker,tag=tm.sp_needs_init] at @s if entity @p[distance=..48] run function trip_monogatari:spirit_realm/init_anchor
function trip_monogatari:spirit_realm/entities/tick_1s
execute at @e[type=minecraft:interaction,tag=tm.spirit_gate_interact] if entity @p[distance=..24] run particle minecraft:portal ~ ~1.4 ~ 0.6 0.9 0.6 0.08 14
execute at @e[type=minecraft:interaction,tag=tm.spirit_return_interact] if entity @p[distance=..24] run particle minecraft:end_rod ~ ~1.0 ~ 0.5 0.6 0.5 0.02 10
execute as @a[scores={tm.sr_trial_id=1..4}] at @s run function trip_monogatari:spirit_realm/trials/tick_player_1s
execute as @a[scores={tm.sr_ritual_t=1..}] at @s run function trip_monogatari:spirit_realm/ritual/tick_1s
function trip_monogatari:celestial/tick_1s
