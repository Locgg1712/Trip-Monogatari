# Attack 05: Single Meteor Impact Explosion (r = 2.8b)
playsound minecraft:entity.generic.explode player @a[distance=..26] ~ ~ ~ 0.8 0.9
particle minecraft:explosion ~ ~0.8 ~ 0.4 0.4 0.4 0 2
particle minecraft:flame ~ ~0.5 ~ 1.4 0.5 1.4 0.1 14
particle minecraft:lava ~ ~0.6 ~ 1.1 0.5 1.1 0.06 6
execute as @a[distance=..2.8,gamemode=!creative,gamemode=!spectator] run damage @s 5.5 minecraft:on_fire
