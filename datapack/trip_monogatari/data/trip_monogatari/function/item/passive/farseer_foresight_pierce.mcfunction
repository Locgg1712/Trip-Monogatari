# Zero-Tick Signature Ability: Thấu Thị Đoạt Hồn (Tâm Linh & Combo 3)
particle minecraft:enchant ~ ~1.2 ~ 0.4 0.5 0.4 0.5 18 force
effect give @s minecraft:glowing 6 0 true
effect give @s minecraft:slowness 2 0 true
damage @s 2.0 trip_monogatari:rpg_magic
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_farseer_beam
