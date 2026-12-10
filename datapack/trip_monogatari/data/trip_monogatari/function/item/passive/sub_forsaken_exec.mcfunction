execute store result score @p[distance=..7] tm.wp_cd run time query gametime
particle minecraft:sonic_boom ~ ~1.1 ~ 0 0 0 0 1 force
particle minecraft:sculk_charge_pop ~ ~1 ~ 0.8 0.8 0.8 0.1 22 force
playsound minecraft:entity.warden.sonic_boom player @a[distance=..24] ~ ~ ~ 0.8 1.2
damage @s 6.5 trip_monogatari:rpg_pierce
effect give @p[distance=..7] minecraft:absorption 5 0 true
