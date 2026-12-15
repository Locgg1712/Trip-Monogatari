# Phase 5 Boss Engine 1-second player-bounded Phase Aura tick (only active Phase 2/3 bosses within 56b of players)
execute at @a as @e[tag=trip_boss,tag=tm.phase.2,tag=!tm.phase.3,tag=!tm.aura_ticked,distance=..56] at @s run function trip_monogatari:boss_engine/aura_p2_dispatch
execute at @a as @e[tag=trip_boss,tag=tm.phase.3,tag=!tm.aura_ticked,distance=..56] at @s run function trip_monogatari:boss_engine/aura_p3_dispatch
execute at @a run tag @e[tag=trip_boss,tag=tm.aura_ticked,distance=..64] remove tm.aura_ticked
