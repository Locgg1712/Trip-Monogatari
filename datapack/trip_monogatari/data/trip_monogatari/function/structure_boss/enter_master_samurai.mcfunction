# Zero-Tick Structure Guardian: Shogun — Kiếm Thánh (Đền Thánh Tích / Đền Chiến Đấu T6 / Tháp Phương Đông)
advancement revoke @s only trip_monogatari:event/loc_guard_master_samurai
execute unless entity @e[type=marker,tag=tm.guard_claimed_master_samurai,distance=..96] run function trip_monogatari:structure_boss/spawn_master_samurai
