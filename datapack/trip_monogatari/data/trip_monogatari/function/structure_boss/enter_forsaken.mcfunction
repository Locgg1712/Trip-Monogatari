# Zero-Tick Structure Guardian: The Forsaken — Ác Ma Hắc Ám (Thành Cổ Ancient City (DnT Overhaul) / Đại Điện Phong Ấn)
advancement revoke @s only trip_monogatari:event/loc_guard_forsaken
execute unless entity @e[type=marker,tag=tm.guard_claimed_forsaken,distance=..96] run function trip_monogatari:structure_boss/spawn_forsaken
