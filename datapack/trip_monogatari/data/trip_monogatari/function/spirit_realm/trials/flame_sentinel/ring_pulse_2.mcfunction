# Attack 04: Ring of Cinders — Expanding Annulus Pulse 2 (r = 5.2..7.0b)
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run playsound minecraft:entity.blaze.shoot player @a[distance=..24] ~ ~ ~ 0.85 1.1
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:flame ~6.1 ~0.5 ~ 0.4 0.3 2.0 0.03 12
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:flame ~-6.1 ~0.5 ~ 0.4 0.3 2.0 0.03 12
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:flame ~ ~0.5 ~6.1 2.0 0.3 0.4 0.03 12
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:flame ~ ~0.5 ~-6.1 2.0 0.3 0.4 0.03 12
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] as @a[distance=5.2..7.0,gamemode=!creative,gamemode=!spectator] run damage @s 4.0 minecraft:on_fire
execute if entity @e[type=minecraft:marker,tag=tm.fs_ring] run schedule function trip_monogatari:spirit_realm/trials/flame_sentinel/ring_pulse_3 10t replace
