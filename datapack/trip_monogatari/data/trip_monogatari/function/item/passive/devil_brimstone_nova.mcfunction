# Zero-Tick V2 Ability: Trừng Phạt Lưu Huỳnh (Thiêu Đốt & Trừng Phạt (3.5s CD))
particle minecraft:flame ~ ~1 ~ 0.35 0.45 0.35 0.05 12 force
execute store result score #onfire tm.misc run data get entity @s Fire 1
data modify entity @s Fire set value 80s
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @p[distance=..8] tm.wp_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @p[distance=..8] tm.wp_cd
execute if score #diff tm.misc matches 70.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/passive/sub_devil_gate
