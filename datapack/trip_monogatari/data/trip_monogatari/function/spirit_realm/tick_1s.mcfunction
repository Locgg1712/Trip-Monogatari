# Wave D1 — Spirit Realm 1-second loop (markers, ambient idle VFX, trials, rituals, menu trigger)
scoreboard players enable @a tm_spirit
execute as @a[scores={tm_spirit=1..}] at @s run function trip_monogatari:spirit_realm/trigger_menu

# Initialize newly generated structure anchors when a player is nearby
execute as @e[type=minecraft:marker,tag=tm.sp_needs_init] at @s if entity @p[distance=..48] run function trip_monogatari:spirit_realm/init_anchor

# Ambient Spirit idle VFX (<= 10 particles each, player-proximity gated!)
execute at @e[type=minecraft:interaction,tag=tm.spirit_npc.cinderheart] if entity @p[distance=..28] run particle minecraft:flame ~ ~1.2 ~ 0.45 0.55 0.45 0.015 8
execute at @e[type=minecraft:interaction,tag=tm.spirit_npc.nymara] if entity @p[distance=..28] run particle minecraft:bubble_pop ~ ~1.2 ~ 0.5 0.5 0.5 0.02 8
execute at @e[type=minecraft:interaction,tag=tm.spirit_npc.zephyra] if entity @p[distance=..28] run particle minecraft:cloud ~ ~1.3 ~ 0.45 0.45 0.45 0.015 6
execute at @e[type=minecraft:interaction,tag=tm.spirit_npc.terrava] if entity @p[distance=..28] run particle minecraft:happy_villager ~ ~1.2 ~ 0.55 0.55 0.55 0.02 8
execute at @e[type=minecraft:interaction,tag=tm.spirit_gate_interact] if entity @p[distance=..24] run particle minecraft:portal ~ ~1.4 ~ 0.6 0.9 0.6 0.08 14
execute at @e[type=minecraft:interaction,tag=tm.spirit_return_interact] if entity @p[distance=..24] run particle minecraft:end_rod ~ ~1.0 ~ 0.5 0.6 0.5 0.02 10

# Tick active elemental trials & rituals
execute as @a[scores={tm.sr_trial_id=1..4}] at @s run function trip_monogatari:spirit_realm/trials/tick_player_1s
execute as @a[scores={tm.sr_ritual_t=1..}] at @s run function trip_monogatari:spirit_realm/ritual/tick_1s

# Tick Celestial Events
function trip_monogatari:celestial/tick_1s
