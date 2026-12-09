# Zero-Tick Signature Ability: Tân Tinh Lưu Huỳnh (Hỏa Ngục & Combo 3)
particle minecraft:flame ~ ~1 ~ 0.4 0.5 0.4 0.06 16 force
playsound minecraft:item.firecharge.use player @a[distance=..16] ~ ~ ~ 0.55 1.0
ignite @s 5
damage @s 2.5 trip_monogatari:rpg_magic
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_devil_nova
