# Zero-Tick Signature Ability: Tan Chảy Lò Phản Ứng (Phóng Xạ & Combo 3)
particle minecraft:happy_villager ~ ~1 ~ 0.5 0.5 0.5 0.1 14 force
playsound minecraft:entity.creeper.primed player @a[distance=..16] ~ ~ ~ 0.45 1.7
effect give @s minecraft:poison 4 1 true
damage @s 2.0 trip_monogatari:rpg_magic
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_tremor_meltdown
