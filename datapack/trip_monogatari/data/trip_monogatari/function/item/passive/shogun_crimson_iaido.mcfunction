# Zero-Tick V2 Ability: Nhất Kích Cư Hợp (Kỹ Thuật Combo 4 (4s CD))
particle minecraft:sweep_attack ~ ~1.1 ~ 0.25 0.15 0.25 0 1 force
playsound minecraft:entity.player.attack.sweep player @a[distance=..16] ~ ~ ~ 0.65 1.35
scoreboard players add @p[distance=..7] tm.combo 1
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @p[distance=..8] tm.wp_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @p[distance=..8] tm.wp_cd
execute if score #diff tm.misc matches 80.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/passive/sub_shogun_gate
