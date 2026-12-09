# Zero-Tick Signature Ability: Từ Trường Lôi Đình (Lôi Từ & Combo 3)
particle minecraft:electric_spark ~ ~1 ~ 0.4 0.6 0.4 0.1 18 force
execute store result score #roll tm.misc run random value 1..100
execute if score #roll tm.misc matches 1..30 run summon minecraft:lightning_bolt ~ ~ ~
damage @s 2.0 trip_monogatari:rpg_magic
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_magnetron_storm
