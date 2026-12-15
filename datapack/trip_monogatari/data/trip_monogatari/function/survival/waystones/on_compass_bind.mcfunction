advancement revoke @s only trip_monogatari:event/waystone_bind_compass
execute unless score #waystones tm.cfg matches 1 run return 0
function trip_monogatari:survival/waystones/save_here
