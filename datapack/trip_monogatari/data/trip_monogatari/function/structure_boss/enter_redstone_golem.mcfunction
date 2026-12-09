# Zero-Tick Structure Guardian: Redstone Golem — Cỗ Máy Hủy Diệt (Phòng Thí Nghiệm Biển Sâu / Tháp Kỹ Sư / Đền Chiến Đấu T4–T5)
advancement revoke @s only trip_monogatari:event/loc_guard_redstone_golem
execute unless entity @e[type=marker,tag=tm.guard_claimed_redstone_golem,distance=..96] run function trip_monogatari:structure_boss/spawn_redstone_golem
