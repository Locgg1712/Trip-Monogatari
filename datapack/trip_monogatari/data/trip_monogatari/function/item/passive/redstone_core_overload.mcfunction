# Zero-Tick V2 Ability: Mìn Lõi Redstone (Đặt Mìn Hẹn Giờ 1s (5s CD))
particle minecraft:flame ~ ~1 ~ 0.35 0.35 0.35 0.03 8 force
playsound minecraft:entity.iron_golem.attack player @a[distance=..16] ~ ~ ~ 0.5 1.05
scoreboard players add @p[distance=..7] tm.combo 1
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @p[distance=..8] tm.wp_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @p[distance=..8] tm.wp_cd
execute if score #diff tm.misc matches 100.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/passive/sub_redstone_gate
