# Zero-Tick V2 Ability: Dấu Ấn Thiên Giới (Cung Hỗ Trợ Party (4s CD))
particle minecraft:end_rod ~ ~1.2 ~ 0.7 0.5 0.7 0.04 14 force
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @p[distance=..8] tm.wp_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @p[distance=..8] tm.wp_cd
execute if score #diff tm.misc matches 80.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/passive/sub_freya_mark
