# Zero-Tick V2 Ability: Áp Suất Hải Thần (Thủy Áp & Nước (4s CD))
particle minecraft:splash ~ ~1 ~ 0.45 0.45 0.45 0.14 16 force
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @p[distance=..8] tm.wp_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @p[distance=..8] tm.wp_cd
execute if score #diff tm.misc matches 80.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/passive/sub_aegir_pressure
