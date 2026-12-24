# Pure-datapack 120-tick (6.0s) Stellarity-style End Portal opening cinematic
scoreboard players add @s tm.clock 1
execute if score @s tm.clock matches 4 run function trip_monogatari:end_remastered/portal/anim/f_01
execute if score @s tm.clock matches 8 run function trip_monogatari:end_remastered/portal/anim/f_02
execute if score @s tm.clock matches 12 run function trip_monogatari:end_remastered/portal/anim/f_03
execute if score @s tm.clock matches 16 run function trip_monogatari:end_remastered/portal/anim/f_04
execute if score @s tm.clock matches 20 run function trip_monogatari:end_remastered/portal/anim/f_05
execute if score @s tm.clock matches 24 run function trip_monogatari:end_remastered/portal/anim/f_06
execute if score @s tm.clock matches 28 run function trip_monogatari:end_remastered/portal/anim/f_07
execute if score @s tm.clock matches 32 run function trip_monogatari:end_remastered/portal/anim/f_08
execute if score @s tm.clock matches 36 run function trip_monogatari:end_remastered/portal/anim/f_09
execute if score @s tm.clock matches 40 run function trip_monogatari:end_remastered/portal/anim/f_10
execute if score @s tm.clock matches 44 run function trip_monogatari:end_remastered/portal/anim/f_11
execute if score @s tm.clock matches 48 run function trip_monogatari:end_remastered/portal/anim/f_12
execute if score @s tm.clock matches 52 run function trip_monogatari:end_remastered/portal/anim/f_13
execute if score @s tm.clock matches 56 run function trip_monogatari:end_remastered/portal/anim/f_14
execute if score @s tm.clock matches 60 run function trip_monogatari:end_remastered/portal/anim/f_15
execute if score @s tm.clock matches 64 run function trip_monogatari:end_remastered/portal/anim/f_16
execute if score @s tm.clock matches 68 run function trip_monogatari:end_remastered/portal/anim/f_17
execute if score @s tm.clock matches 72 run function trip_monogatari:end_remastered/portal/anim/f_18
execute if score @s tm.clock matches 76 run function trip_monogatari:end_remastered/portal/anim/f_19
execute if score @s tm.clock matches 80 run function trip_monogatari:end_remastered/portal/anim/f_20
execute if score @s tm.clock matches 84 run function trip_monogatari:end_remastered/portal/anim/f_21
execute if score @s tm.clock matches 88 run function trip_monogatari:end_remastered/portal/anim/f_22
execute if score @s tm.clock matches 92 run function trip_monogatari:end_remastered/portal/anim/f_23
execute if score @s tm.clock matches 96 run function trip_monogatari:end_remastered/portal/anim/f_24
execute if score @s tm.clock matches 100 run function trip_monogatari:end_remastered/portal/anim/f_25
execute if score @s tm.clock matches 104 run function trip_monogatari:end_remastered/portal/anim/f_26
execute if score @s tm.clock matches 108 run function trip_monogatari:end_remastered/portal/anim/f_27
execute if score @s tm.clock matches 112 run function trip_monogatari:end_remastered/portal/anim/f_28
execute if score @s tm.clock matches 116 run function trip_monogatari:end_remastered/portal/anim/f_29
execute if score @s tm.clock matches 120 run tag @s remove tm.portal_cinematic
execute if score @s tm.clock matches 120 run tag @s add tm.portal_orbit_hub
execute if score @s tm.clock matches 120 run scoreboard players set @s tm.clock 0
