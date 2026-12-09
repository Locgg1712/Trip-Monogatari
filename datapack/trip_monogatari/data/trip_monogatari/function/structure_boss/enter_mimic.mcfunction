# Zero-Tick Structure Guardian: Mimic — Rương Quái Ăn Thịt (Đền Rừng / Di Tích Sa Mạc / Mimic Desert / Hầm Ngục)
advancement revoke @s only trip_monogatari:event/loc_guard_mimic
execute unless entity @e[type=marker,tag=tm.guard_claimed_mimic,distance=..96] run function trip_monogatari:structure_boss/spawn_mimic
