# Attack 04: Ring of Cinders — Expanding Annulus Pulse 3 & Final Detonation (r = 7.4..9.2b)
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run playsound minecraft:entity.firework_rocket.blast player @a[distance=..24] ~ ~ ~ 0.9 0.8
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:lava ~8.3 ~0.5 ~ 0.5 0.3 2.4 0.04 10
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:lava ~-8.3 ~0.5 ~ 0.5 0.3 2.4 0.04 10
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:lava ~ ~0.5 ~8.3 2.4 0.3 0.5 0.04 10
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run particle minecraft:lava ~ ~0.5 ~-8.3 2.4 0.3 0.5 0.04 10
execute as @e[type=minecraft:marker,tag=tm.fs_ring] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] as @a[distance=7.4..9.2,gamemode=!creative,gamemode=!spectator] run damage @s 4.5 minecraft:on_fire
kill @e[type=minecraft:marker,tag=tm.fs_ring]
