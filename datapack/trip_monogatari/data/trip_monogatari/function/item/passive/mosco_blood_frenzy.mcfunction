# Zero-Tick Signature Ability: Cơn Đói Huyết Tương (Hấp Huyết & Combo 3)
particle minecraft:crimson_spore ~ ~1 ~ 0.4 0.5 0.4 0.05 16 force
playsound minecraft:entity.phantom.bite player @a[distance=..16] ~ ~ ~ 0.55 1.2
effect give @s minecraft:weakness 3 0 true
effect give @p[distance=..7] minecraft:regeneration 2 1 true
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 3.. run function trip_monogatari:item/passive/sub_mosco_frenzy
