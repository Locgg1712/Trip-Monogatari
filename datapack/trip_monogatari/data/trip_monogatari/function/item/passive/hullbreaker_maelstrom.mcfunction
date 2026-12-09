# Zero-Tick Signature Ability: Áp Suất Vực Thẳm (Vực Sâu & Combo 3)
particle minecraft:splash ~ ~1 ~ 0.5 0.5 0.5 0.15 20 force
playsound minecraft:entity.player.splash player @a[distance=..16] ~ ~ ~ 0.6 1.2
effect give @s minecraft:slowness 3 1 true
damage @s 2.5 trip_monogatari:rpg_magic
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_hullbreaker_vortex
