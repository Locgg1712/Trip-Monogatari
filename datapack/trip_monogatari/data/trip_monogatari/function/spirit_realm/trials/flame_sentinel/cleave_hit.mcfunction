# Attack 01: Flame Cleave — Active Horizontal Arc Hitbox (130 deg, ~4.8b range)
execute as @n[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run data merge entity @s {interpolation_duration:5,start_interpolation:0,transformation:{left_rotation:[0.08f,-0.38f,0f,0.92f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0.25f],scale:[1.65f,1.65f,1.65f]}}
playsound minecraft:entity.player.attack.sweep player @a[distance=..22] ~ ~ ~ 1.0 0.7
playsound minecraft:entity.blaze.shoot player @a[distance=..22] ~ ~ ~ 0.9 0.9
# Curved flame slash arc VFX (<= 56 particles)
particle minecraft:flame ^-2.8 ^0.5 ^2.2 0.25 0.15 0.25 0.05 10
particle minecraft:flame ^-1.4 ^0.5 ^3.4 0.25 0.15 0.25 0.05 12
particle minecraft:flame ^0.0 ^0.5 ^3.8 0.25 0.15 0.25 0.05 12
particle minecraft:flame ^1.4 ^0.5 ^3.4 0.25 0.15 0.25 0.05 12
particle minecraft:flame ^2.8 ^0.5 ^2.2 0.25 0.15 0.25 0.05 10
particle minecraft:lava ^0 ^0.5 ^3.0 1.4 0.3 0.8 0.02 6
# Directional fan hitbox anchored forward of the guardian (safe behind guardian!)
execute positioned ^ ^ ^2.8 as @a[distance=..2.6,gamemode=!creative,gamemode=!spectator] run damage @s 4.5 minecraft:on_fire
execute positioned ^-2.0 ^ ^2.2 as @a[distance=..1.8,gamemode=!creative,gamemode=!spectator] run damage @s 4.0 minecraft:on_fire
execute positioned ^2.0 ^ ^2.2 as @a[distance=..1.8,gamemode=!creative,gamemode=!spectator] run damage @s 4.0 minecraft:on_fire
