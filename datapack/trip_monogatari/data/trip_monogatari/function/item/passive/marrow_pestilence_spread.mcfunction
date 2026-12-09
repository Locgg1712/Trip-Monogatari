# Zero-Tick Signature Ability: Ôn Dịch Lây Lan (Ôn Dịch & Combo 3)
particle minecraft:sneeze ~ ~1 ~ 0.4 0.4 0.4 0.04 14 force
effect give @s minecraft:wither 4 0 true
effect give @s minecraft:poison 4 0 true
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_marrow_plague
