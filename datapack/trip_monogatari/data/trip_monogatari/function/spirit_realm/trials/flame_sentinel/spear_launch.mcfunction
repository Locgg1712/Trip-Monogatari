# Attack 02: Blazing Spear — Phase D Launch (locks direction toward player at release)
execute as @e[type=minecraft:marker,tag=tm.fs_spear] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..10] run tp @s ~ ~ ~ facing entity @p[distance=..24] eyes
execute as @e[type=minecraft:marker,tag=tm.fs_spear] at @s run playsound minecraft:entity.blaze.shoot player @a[distance=..24] ~ ~ ~ 1.0 1.35
execute as @e[type=minecraft:marker,tag=tm.fs_spear] at @s run particle minecraft:flame ~ ~ ~ 0.3 0.3 0.3 0.12 16
function trip_monogatari:spirit_realm/trials/flame_sentinel/spear_step
