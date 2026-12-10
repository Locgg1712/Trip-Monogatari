# Zero-Tick V2 Ability: Tiếng Thét Sóng Âm (Hành Quyết Quái / Stagger Boss (5s CD))
particle minecraft:sculk_soul ~ ~1 ~ 0.3 0.45 0.3 0.04 10 force
playsound minecraft:entity.warden.attack_impact player @a[distance=..16] ~ ~ ~ 0.6 1.3
execute store result score #maxhp tm.misc run attribute @s minecraft:max_health get 1
execute store result score #hp tm.misc run data get entity @s Health 1
execute store result score #now tm.misc run time query gametime
scoreboard players set #cd_ok tm.misc 0
execute unless score @p[distance=..8] tm.wp_cd matches 1.. run scoreboard players set #cd_ok tm.misc 1
scoreboard players operation #diff tm.misc = #now tm.misc
scoreboard players operation #diff tm.misc -= @p[distance=..8] tm.wp_cd
execute if score #diff tm.misc matches 100.. run scoreboard players set #cd_ok tm.misc 1
execute if score #cd_ok tm.misc matches 1 run function trip_monogatari:item/passive/sub_forsaken_gate
