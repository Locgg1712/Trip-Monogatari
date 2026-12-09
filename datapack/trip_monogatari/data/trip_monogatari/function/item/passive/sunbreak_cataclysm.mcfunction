# Zero-Tick Signature Ability: Đại Họa Thiên Thạch (Cận Chiến & Combo 3)
particle minecraft:lava ~ ~1 ~ 0.4 0.4 0.4 0.05 10 force
particle minecraft:flame ~ ~1 ~ 0.4 0.5 0.4 0.06 14 force
playsound minecraft:item.firecharge.use player @a[distance=..16] ~ ~ ~ 0.55 0.9
ignite @s 5
damage @s 2.5 trip_monogatari:rpg_magic
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_sunbreak_burst
