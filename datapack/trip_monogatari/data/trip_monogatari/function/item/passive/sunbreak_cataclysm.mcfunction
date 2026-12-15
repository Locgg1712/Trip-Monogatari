# Zero-Tick V2 Ability: Nhật Thực Có Báo Trước (Bùng Nổ Có Báo Trước 0.8s (6s CD))
particle minecraft:flame ~ ~1 ~ 0.35 0.45 0.35 0.05 10 force
data modify entity @s Fire set value 80s
scoreboard players add @p[distance=..7] tm.combo 1
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @p[distance=..8] tm.wp_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @p[distance=..8] tm.wp_cd
execute if score #diff tm.misc matches 120.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/passive/sub_sunbreak_gate
