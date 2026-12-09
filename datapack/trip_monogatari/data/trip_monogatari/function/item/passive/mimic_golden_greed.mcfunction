# Zero-Tick Signature Ability: Tham Lam Hút Huyết (Siêu Nhanh & Combo 4)
particle minecraft:crit ~ ~1 ~ 0.3 0.4 0.3 0.08 8 force
effect give @p[distance=..7] minecraft:regeneration 2 0 true
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 4.. run function trip_monogatari:item/passive/sub_mimic_chomp
