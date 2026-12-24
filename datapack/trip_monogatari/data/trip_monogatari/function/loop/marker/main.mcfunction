# Unified marker dispatch (zero extra @e scans!)
execute if entity @s[tag=tm.fld_anchor] run function trip_monogatari:mechanic/fast_leaf_decay/tick_anchor
execute if entity @s[tag=tm.portal_cinematic] run function trip_monogatari:end_remastered/portal/cinematic_tick
execute if entity @s[tag=tm.portal_orbit_hub] run function trip_monogatari:end_remastered/portal/orbit_tick
execute if entity @s[tag=tm.summon_ritual] run function trip_monogatari:boss/ritual_tick
execute if entity @s[tag=tm.forge_altar] run function trip_monogatari:altar/tick
execute if entity @s[tag=tm.summon_altar] run function trip_monogatari:summon_altar/tick
execute if entity @s[tag=tm.lava_fish_node] run function trip_monogatari:fishing/lava_node/tick
execute if entity @s[tag=tm.vfx_ctrl] run function trip_monogatari:boss_vfx/tick_ctrl
execute if entity @s[tag=tm.wp_telegraph] run function trip_monogatari:item/active/tick_telegraph
execute if score #tick tm.clock matches 0 if entity @s[tag=tm.waystone_node] run function trip_monogatari:survival/waystones/tick_node
execute if score #tick_4t tm.clock matches 0 if entity @s[tag=tm.se_root,tag=tm.se_flight_v3] if entity @p[distance=..48] run function trip_monogatari:spirit_realm/entities/nearby
