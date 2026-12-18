# Attack 03: Inferno Slam — Active Circular Shockwave Hitbox
execute as @n[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run data merge entity @s {interpolation_duration:4,start_interpolation:0,transformation:{left_rotation:[0.22f,0f,0f,0.97f],right_rotation:[0f,0f,0f,1f],translation:[0f,-0.35f,0f],scale:[1.65f,1.65f,1.65f]}}
playsound minecraft:entity.generic.explode player @a[distance=..24] ~ ~ ~ 0.9 0.75
particle minecraft:flame ~ ~0.3 ~ 3.2 0.25 3.2 0.14 48
particle minecraft:lava ~ ~0.4 ~ 2.4 0.3 2.4 0.08 16
# Ground-level shockwave damage (players inside 5.2b radius near ground)
execute as @a[distance=..5.2,gamemode=!creative,gamemode=!spectator] run damage @s 5.0 minecraft:on_fire
