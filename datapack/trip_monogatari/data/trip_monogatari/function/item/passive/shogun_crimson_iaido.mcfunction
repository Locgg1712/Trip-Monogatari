# Zero-Tick Signature Ability: Nhất Kích Cư Hợp (Xuyên Giáp & Combo 4)
particle minecraft:sweep_attack ~ ~1.1 ~ 0.3 0.2 0.3 0 2 force
playsound minecraft:entity.player.attack.sweep player @a[distance=..16] ~ ~ ~ 0.75 1.3
effect give @s minecraft:weakness 3 0 true
damage @s 2.0 trip_monogatari:rpg_pierce
scoreboard players add @p[distance=..7] tm.combo 1
execute if score @p[distance=..7] tm.combo matches 4.. run function trip_monogatari:item/passive/sub_shogun_storm
