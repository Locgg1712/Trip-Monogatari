scoreboard players set @p[distance=..7] tm.combo 0
execute store result score @p[distance=..7] tm.wp_cd run time query gametime
particle minecraft:sweep_attack ~ ~1.1 ~ 1.0 0.25 1.0 0 5 force
particle minecraft:crimson_spore ~ ~1 ~ 1.0 0.4 1.0 0.06 20 force
playsound minecraft:entity.player.attack.crit player @a[distance=..20] ~ ~ ~ 0.95 1.0
damage @s 4.5 trip_monogatari:rpg_pierce
effect give @p[distance=..7] minecraft:speed 3 1 true
