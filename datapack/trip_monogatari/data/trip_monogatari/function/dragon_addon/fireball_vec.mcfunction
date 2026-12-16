execute store result score #dx0 tm.misc run data get entity @s Pos[0] 100
execute store result score #dy0 tm.misc run data get entity @s Pos[1] 100
execute store result score #dz0 tm.misc run data get entity @s Pos[2] 100
tp @s ^ ^ ^1
execute store result score #dx1 tm.misc run data get entity @s Pos[0] 100
execute store result score #dy1 tm.misc run data get entity @s Pos[1] 100
execute store result score #dz1 tm.misc run data get entity @s Pos[2] 100
scoreboard players operation #dx1 tm.misc -= #dx0 tm.misc
scoreboard players operation #dy1 tm.misc -= #dy0 tm.misc
scoreboard players operation #dz1 tm.misc -= #dz0 tm.misc
summon minecraft:dragon_fireball ^ ^ ^2 {Tags:["tm.drg_fb"],acceleration_power:0.12d}
execute store result entity @n[type=minecraft:dragon_fireball,tag=tm.drg_fb] Motion[0] double 0.014 run scoreboard players get #dx1 tm.misc
execute store result entity @n[type=minecraft:dragon_fireball,tag=tm.drg_fb] Motion[1] double 0.014 run scoreboard players get #dy1 tm.misc
execute store result entity @n[type=minecraft:dragon_fireball,tag=tm.drg_fb] Motion[2] double 0.014 run scoreboard players get #dz1 tm.misc
tag @n[type=minecraft:dragon_fireball,tag=tm.drg_fb] remove tm.drg_fb
particle minecraft:dust{color:[0.92,0.28,0.86],scale:1.6} ^ ^ ^2 0.6 0.6 0.6 0.05 10 force @a[distance=..96]
particle minecraft:dragon_breath ^ ^ ^2 0.5 0.5 0.5 0.06 6 force @a[distance=..96]
playsound minecraft:entity.ender_dragon.shoot hostile @a[distance=..96] ~ ~ ~ 2.0 0.9
