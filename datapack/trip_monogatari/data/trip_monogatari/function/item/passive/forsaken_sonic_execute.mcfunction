# Zero-Tick Signature Ability: Tiếng Thét Sóng Âm (Sóng Âm & Hành Quyết)
particle minecraft:sculk_soul ~ ~1 ~ 0.35 0.5 0.35 0.05 14 force
playsound minecraft:entity.warden.attack_impact player @a[distance=..16] ~ ~ ~ 0.65 1.3
damage @s 3.0 trip_monogatari:rpg_magic
effect give @s minecraft:darkness 3 0 true
execute store result score #hp tm.misc run data get entity @s Health 1
execute if score #hp tm.misc matches 1..16 run function trip_monogatari:item/passive/sub_forsaken_exec
