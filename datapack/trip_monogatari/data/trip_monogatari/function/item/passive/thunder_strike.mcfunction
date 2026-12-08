# Zero-Tick Passive: Lôi Điện Nam Châm
particle minecraft:electric_spark ~ ~1 ~ 0.4 0.6 0.4 0.1 18 force
execute store result score #roll tm.misc run random value 1..100
execute if score #roll tm.misc matches 1..25 run summon minecraft:lightning_bolt ~ ~ ~
damage @s 2.0 trip_monogatari:rpg_magic
