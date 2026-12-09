# Zero-Tick Signature Ability: Quá Tải Lõi Lò (Lõi Lò & Combo 3)
particle minecraft:flame ~ ~1 ~ 0.4 0.4 0.4 0.05 12 force
playsound minecraft:entity.iron_golem.attack player @a[distance=..16] ~ ~ ~ 0.5 1.1
damage @s 2.0 trip_monogatari:rpg_magic
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_redstone_mine
