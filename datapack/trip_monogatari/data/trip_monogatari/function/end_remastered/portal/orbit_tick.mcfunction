# Auto-clean all 12 orbiting Eye Orbs if the End Portal center block is broken
execute unless block ~ ~ ~ minecraft:end_portal run return run function trip_monogatari:end_remastered/portal/cleanup_orbit
# Zero TPS cost when no players are nearby
execute unless entity @a[distance=..36] run return 0
# Advance smoothly every 4 ticks (teleport_duration=4 gives silky 60 FPS interpolation)
execute unless score #tick_4t tm.clock matches 0 run return 0
scoreboard players add @s tm.clock 1
execute if score @s tm.clock matches 36.. run scoreboard players set @s tm.clock 0
execute if score @s tm.clock matches 0 run function trip_monogatari:end_remastered/portal/orbit/s_00
execute if score @s tm.clock matches 1 run function trip_monogatari:end_remastered/portal/orbit/s_01
execute if score @s tm.clock matches 2 run function trip_monogatari:end_remastered/portal/orbit/s_02
execute if score @s tm.clock matches 3 run function trip_monogatari:end_remastered/portal/orbit/s_03
execute if score @s tm.clock matches 4 run function trip_monogatari:end_remastered/portal/orbit/s_04
execute if score @s tm.clock matches 5 run function trip_monogatari:end_remastered/portal/orbit/s_05
execute if score @s tm.clock matches 6 run function trip_monogatari:end_remastered/portal/orbit/s_06
execute if score @s tm.clock matches 7 run function trip_monogatari:end_remastered/portal/orbit/s_07
execute if score @s tm.clock matches 8 run function trip_monogatari:end_remastered/portal/orbit/s_08
execute if score @s tm.clock matches 9 run function trip_monogatari:end_remastered/portal/orbit/s_09
execute if score @s tm.clock matches 10 run function trip_monogatari:end_remastered/portal/orbit/s_10
execute if score @s tm.clock matches 11 run function trip_monogatari:end_remastered/portal/orbit/s_11
execute if score @s tm.clock matches 12 run function trip_monogatari:end_remastered/portal/orbit/s_12
execute if score @s tm.clock matches 13 run function trip_monogatari:end_remastered/portal/orbit/s_13
execute if score @s tm.clock matches 14 run function trip_monogatari:end_remastered/portal/orbit/s_14
execute if score @s tm.clock matches 15 run function trip_monogatari:end_remastered/portal/orbit/s_15
execute if score @s tm.clock matches 16 run function trip_monogatari:end_remastered/portal/orbit/s_16
execute if score @s tm.clock matches 17 run function trip_monogatari:end_remastered/portal/orbit/s_17
execute if score @s tm.clock matches 18 run function trip_monogatari:end_remastered/portal/orbit/s_18
execute if score @s tm.clock matches 19 run function trip_monogatari:end_remastered/portal/orbit/s_19
execute if score @s tm.clock matches 20 run function trip_monogatari:end_remastered/portal/orbit/s_20
execute if score @s tm.clock matches 21 run function trip_monogatari:end_remastered/portal/orbit/s_21
execute if score @s tm.clock matches 22 run function trip_monogatari:end_remastered/portal/orbit/s_22
execute if score @s tm.clock matches 23 run function trip_monogatari:end_remastered/portal/orbit/s_23
execute if score @s tm.clock matches 24 run function trip_monogatari:end_remastered/portal/orbit/s_24
execute if score @s tm.clock matches 25 run function trip_monogatari:end_remastered/portal/orbit/s_25
execute if score @s tm.clock matches 26 run function trip_monogatari:end_remastered/portal/orbit/s_26
execute if score @s tm.clock matches 27 run function trip_monogatari:end_remastered/portal/orbit/s_27
execute if score @s tm.clock matches 28 run function trip_monogatari:end_remastered/portal/orbit/s_28
execute if score @s tm.clock matches 29 run function trip_monogatari:end_remastered/portal/orbit/s_29
execute if score @s tm.clock matches 30 run function trip_monogatari:end_remastered/portal/orbit/s_30
execute if score @s tm.clock matches 31 run function trip_monogatari:end_remastered/portal/orbit/s_31
execute if score @s tm.clock matches 32 run function trip_monogatari:end_remastered/portal/orbit/s_32
execute if score @s tm.clock matches 33 run function trip_monogatari:end_remastered/portal/orbit/s_33
execute if score @s tm.clock matches 34 run function trip_monogatari:end_remastered/portal/orbit/s_34
execute if score @s tm.clock matches 35 run function trip_monogatari:end_remastered/portal/orbit/s_35
