# Right-click harvest & replant mature crop via short raycast
advancement revoke @s only trip_monogatari:event/ench_replenish
scoreboard players set #rstep tm.ench_tmp 0
execute anchored eyes positioned ^ ^ ^0.5 run function trip_monogatari:enchants/replenish_ray
