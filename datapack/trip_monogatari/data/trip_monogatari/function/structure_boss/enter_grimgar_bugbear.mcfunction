# Zero-Tick Structure Guardian: Grimgar — Chiến Tướng Hung Tàn (Trại Rừng Đen / Hang Độc Toxic Lair / Nhà Cây Illager)
advancement revoke @s only trip_monogatari:event/loc_guard_grimgar_bugbear
execute unless entity @e[type=marker,tag=tm.guard_claimed_grimgar_bugbear,distance=..96] run function trip_monogatari:structure_boss/spawn_grimgar_bugbear
