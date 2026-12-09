# Zero-Tick Signature Ability: Huyết Chiến Cuồng Nộ (Cuồng Chiến & Combo 3)
particle minecraft:angry_villager ~ ~1.3 ~ 0.4 0.3 0.4 0.05 5 force
effect give @s minecraft:mining_fatigue 3 0 true
damage @s 1.5 trip_monogatari:rpg_magic
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_grimgar_rage
