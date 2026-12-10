execute store result score @p[distance=..7] tm.wp_cd run time query gametime
particle minecraft:sculk_charge_pop ~ ~1.1 ~ 0.6 0.6 0.6 0.08 18 force
playsound minecraft:entity.warden.tendril_clicks player @a[distance=..20] ~ ~ ~ 1.0 0.85
effect give @s minecraft:slowness 2 0 true
damage @s 3.0 trip_monogatari:rpg_magic
