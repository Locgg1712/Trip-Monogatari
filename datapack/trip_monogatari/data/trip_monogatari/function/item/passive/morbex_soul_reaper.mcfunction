# Zero-Tick Signature Ability: Gặt Hái Linh Hồn (Tử Linh & Hành Quyết)
particle minecraft:soul ~ ~1 ~ 0.35 0.5 0.35 0.05 14 force
effect give @s minecraft:glowing 5 0 true
damage @s 2.0 trip_monogatari:rpg_magic
execute store result score #hp tm.misc run data get entity @s Health 1
execute if score #hp tm.misc matches 1..14 run function trip_monogatari:item/passive/sub_morbex_reap
