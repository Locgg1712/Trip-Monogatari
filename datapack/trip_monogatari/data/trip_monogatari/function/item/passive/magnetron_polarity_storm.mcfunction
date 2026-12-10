# Zero-Tick V2 Ability: Từ Trường Lôi Đình (Hút Từ & Sét Combo 3 (5s CD))
particle minecraft:electric_spark ~ ~1 ~ 0.35 0.5 0.35 0.08 10 force
effect give @s minecraft:glowing 4 0 true
scoreboard players add @p[distance=..7] tm.combo 1
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @p[distance=..8] tm.wp_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @p[distance=..8] tm.wp_cd
execute if score #diff tm.misc matches 100.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/passive/sub_magnetron_gate
