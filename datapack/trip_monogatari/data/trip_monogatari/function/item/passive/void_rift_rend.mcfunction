# Zero-Tick Signature Ability: Xé Toạc Thực Tại (Xuyên Giáp & Combo 3)
particle minecraft:reverse_portal ~ ~1 ~ 0.35 0.5 0.35 0.08 16 force
playsound minecraft:entity.enderman.teleport player @a[distance=..16] ~ ~ ~ 0.55 1.55
damage @s 2.5 trip_monogatari:rpg_pierce
effect give @s minecraft:levitation 1 0 true
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_void_rift
