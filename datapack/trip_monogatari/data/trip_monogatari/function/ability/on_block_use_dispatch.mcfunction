advancement revoke @s only trip_monogatari:event/bending_use_fire
advancement revoke @s only trip_monogatari:event/bending_use_water
advancement revoke @s only trip_monogatari:event/bending_use_air
advancement revoke @s only trip_monogatari:event/bending_use_earth
execute if score @s tm.b_fired_t matches 1.. run return 0
execute if score @s tm.used_bending matches 1.. run return 0
function trip_monogatari:ability/dispatch
