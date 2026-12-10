# Zero-Tick V2 Ability: Hút Huyết Có Giới Hạn (Găng Hấp Huyết (6s CD))
particle minecraft:crimson_spore ~ ~1 ~ 0.35 0.45 0.35 0.04 10 force
scoreboard players add @p[distance=..7] tm.combo 1
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @p[distance=..8] tm.wp_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @p[distance=..8] tm.wp_cd
execute if score #diff tm.misc matches 120.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/passive/sub_mosco_gate
