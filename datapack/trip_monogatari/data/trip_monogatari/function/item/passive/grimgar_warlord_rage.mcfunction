# Zero-Tick V2 Ability: Cuồng Chiến Đổi Máu (Cuồng Chiến (<=7 Tim · 4s CD))
particle minecraft:angry_villager ~ ~1.2 ~ 0.35 0.3 0.35 0.04 4 force
effect give @s minecraft:mining_fatigue 3 0 true
execute store result score #whp tm.misc run data get entity @p[distance=..7] Health 1
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @p[distance=..8] tm.wp_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @p[distance=..8] tm.wp_cd
execute if score #diff tm.misc matches 80.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/passive/sub_grimgar_gate
