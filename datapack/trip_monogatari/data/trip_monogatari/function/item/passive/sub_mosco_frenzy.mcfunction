scoreboard players set @p[distance=..7] tm.combo 0
execute store result score @p[distance=..7] tm.wp_cd run time query gametime
particle minecraft:heart ~ ~1.7 ~ 0.35 0.25 0.35 0.05 4 force
playsound minecraft:entity.phantom.bite player @a[distance=..20] ~ ~ ~ 0.6 1.25
damage @s 2.0 trip_monogatari:rpg_magic
effect give @p[distance=..7] minecraft:instant_health 1 0 true
