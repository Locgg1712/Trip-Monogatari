# Zero-Tick Sanctuary Summon Altar Discovery for Tremorzilla — Quái Thú Hạt Nhân
advancement revoke @s only trip_monogatari:event/loc_altar_tremorzilla
execute unless entity @e[type=marker,tag=tm.sa_tremorzilla,distance=..110] run function trip_monogatari:summon_altar/place_tremorzilla
