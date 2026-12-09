# Zero-Tick Structure Guardian: The Immortal — Bất Tử Cổ Mộ (Hầm Mộ Catacomb / Undead Crypt / Lăng Mộ Mausoleum)
advancement revoke @s only trip_monogatari:event/loc_guard_the_immortal
execute unless entity @e[type=marker,tag=tm.guard_claimed_the_immortal,distance=..96] run function trip_monogatari:structure_boss/spawn_the_immortal
