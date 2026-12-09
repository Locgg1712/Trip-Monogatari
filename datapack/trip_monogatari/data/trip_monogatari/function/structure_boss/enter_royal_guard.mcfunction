# Zero-Tick Structure Guardian: Royal Guard — Vệ Binh Hoàng Gia (Dinh Thự Illager Manor / Woodland Mansion / Doanh Trại)
advancement revoke @s only trip_monogatari:event/loc_guard_royal_guard
execute unless entity @e[type=marker,tag=tm.guard_claimed_royal_guard,distance=..96] run function trip_monogatari:structure_boss/spawn_royal_guard
