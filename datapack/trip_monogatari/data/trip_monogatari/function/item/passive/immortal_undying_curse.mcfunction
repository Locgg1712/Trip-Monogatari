# Zero-Tick Signature Ability: Lời Nguyền Mộ Cổ (Héo Úa & Hành Quyết)
particle minecraft:soul ~ ~1 ~ 0.4 0.4 0.4 0.05 12 force
effect give @s minecraft:wither 4 0 true
damage @s 1.5 trip_monogatari:rpg_magic
execute store result score #hp tm.misc run data get entity @s Health 1
execute if score #hp tm.misc matches 1..10 run function trip_monogatari:item/passive/sub_immortal_exec
