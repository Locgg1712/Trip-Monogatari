# Zero-Tick Sanctuary Summon Altar Discovery for Void Worm — Rồng Giun Hư Không
advancement revoke @s only trip_monogatari:event/loc_altar_void_worm
execute unless entity @e[type=marker,tag=tm.sa_void_worm,distance=..110] run function trip_monogatari:summon_altar/place_void_worm
