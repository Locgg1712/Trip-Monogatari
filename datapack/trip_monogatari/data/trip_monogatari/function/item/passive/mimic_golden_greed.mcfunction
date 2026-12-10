# Zero-Tick V2 Ability: Tham Lam Săn Kho Báu (Đánh Dấu & Combo 4 (4s CD))
particle minecraft:wax_on ~ ~1 ~ 0.3 0.4 0.3 0.08 8 force
effect give @s minecraft:glowing 5 0 true
scoreboard players add @p[distance=..7] tm.combo 1
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @p[distance=..8] tm.wp_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @p[distance=..8] tm.wp_cd
execute if score #diff tm.misc matches 80.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/passive/sub_mimic_chomp_gate
