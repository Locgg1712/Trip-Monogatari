# Zero-Tick Structure Guardian: Mega Knight — Hắc Kỵ Sĩ (Pháo Đài Mây Skyhold / Căn Cứ Illager Hideout / Lâu Đài Taiga)
advancement revoke @s only trip_monogatari:event/loc_guard_mega_knight
execute unless entity @e[type=marker,tag=tm.guard_claimed_mega_knight,distance=..96] run function trip_monogatari:structure_boss/spawn_mega_knight
