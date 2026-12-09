# Zero-Tick Structure Guardian: Blazing Devil — Ác Quỷ Rực Cháy (Pháo Đài Nether / Nether Keep / Sanctum Incendium)
advancement revoke @s only trip_monogatari:event/loc_guard_blazing_devil
execute unless entity @e[type=marker,tag=tm.guard_claimed_blazing_devil,distance=..96] run function trip_monogatari:structure_boss/spawn_blazing_devil
