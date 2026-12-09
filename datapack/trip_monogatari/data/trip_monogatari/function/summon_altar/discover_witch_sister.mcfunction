# Zero-Tick Sanctuary Summon Altar Discovery for Tam Tỷ Phù Thủy (Witch Sisters)
advancement revoke @s only trip_monogatari:event/loc_altar_witch_sister
execute unless entity @e[type=marker,tag=tm.sa_witch_sister,distance=..110] run function trip_monogatari:summon_altar/place_witch_sister
