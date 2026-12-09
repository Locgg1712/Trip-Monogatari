# Zero-Tick Structure Guardian: The Blighted Marrow — Tướng Xương Dịch Bệnh (Hầm Mộ Dịch Bệnh (Creeping Crypt) / Stronghold / Trại Đầm Lầy)
advancement revoke @s only trip_monogatari:event/loc_guard_blighted_marrow
execute unless entity @e[type=marker,tag=tm.guard_claimed_blighted_marrow,distance=..96] run function trip_monogatari:structure_boss/spawn_blighted_marrow
