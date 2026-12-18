# Attack 04: Ring of Cinders — Expanding Annulus Pulse 1 (r = 3.0..4.8b, safe center < 2.8b!)
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run playsound minecraft:entity.blaze.shoot player @a[distance=..24] ~ ~ ~ 0.9 0.95
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:flame ~3.9 ~0.5 ~ 0.3 0.3 1.4 0.03 10
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:flame ~-3.9 ~0.5 ~ 0.3 0.3 1.4 0.03 10
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:flame ~ ~0.5 ~3.9 1.4 0.3 0.3 0.03 10
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:flame ~ ~0.5 ~-3.9 1.4 0.3 0.3 0.03 10
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] as @a[distance=3.0..4.8,gamemode=!creative,gamemode=!spectator] run damage @s 4.0 minecraft:on_fire
execute if entity @e[type=minecraft:marker,tag=tm.fs_ring] run schedule function trip_monogatari:spirit_realm/trials/flame_sentinel/ring_pulse_2 10t replace
