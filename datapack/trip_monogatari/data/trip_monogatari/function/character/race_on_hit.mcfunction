execute unless score @s tm.race_id matches 8 run return run advancement revoke @s only trip_monogatari:event/race_on_hit
# Beastkin: +12% opening pressure on non-boss ordinary mobs above 80% HP (revokes AFTER /damage to guarantee zero loops!)
tag @s add tm.atk_tmp
execute as @n[type=!#trip_monogatari:invalid_targets,type=!player,tag=!trip_boss,distance=..5.5] run function trip_monogatari:character/beastkin_check_target
tag @s remove tm.atk_tmp
advancement revoke @s only trip_monogatari:event/race_on_hit
