execute store result score @p[distance=..28] tm.wp_cd run time query gametime
particle minecraft:bubble_pop ~ ~1 ~ 0.7 0.6 0.7 0.1 20 force
playsound minecraft:item.trident.thunder player @a[distance=..20] ~ ~ ~ 0.55 1.35
damage @s 2.5 trip_monogatari:rpg_magic
execute if entity @s[nbt={InWater:1b}] run damage @s 2.0 trip_monogatari:rpg_magic
execute at @p[distance=..28] if block ~ ~ ~ minecraft:water run damage @s 2.0 trip_monogatari:rpg_magic
effect give @p[distance=..28] minecraft:dolphins_grace 4 0 true
effect give @p[distance=..28] minecraft:conduit_power 4 0 true
