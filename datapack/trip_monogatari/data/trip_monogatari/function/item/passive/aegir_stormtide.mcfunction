# Zero-Tick Signature Ability: Lôi Triều Hải Thần (Cận Chiến & Ném Đinh Ba)
particle minecraft:splash ~ ~1 ~ 0.5 0.5 0.5 0.15 20 force
playsound minecraft:item.trident.thunder player @a[distance=..20] ~ ~ ~ 0.5 1.4
effect give @s minecraft:slowness 3 1 true
damage @s 2.5 trip_monogatari:rpg_magic
execute store result score #roll tm.misc run random value 1..100
execute if score #roll tm.misc matches 1..35 run function trip_monogatari:item/passive/sub_aegir_bolt
