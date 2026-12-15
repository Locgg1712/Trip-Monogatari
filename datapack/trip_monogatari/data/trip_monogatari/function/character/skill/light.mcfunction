scoreboard players set #skill_cd tm.misc 240
scoreboard players set #steps tm.misc 14
playsound minecraft:block.beacon.power_select player @a[distance=..20] ~ ~ ~ 0.8 1.5
execute anchored eyes positioned ^ ^ ^1.0 run function trip_monogatari:character/skill/light_ray
tag @e[type=!player,tag=tm.holy_hit,distance=..20] remove tm.holy_hit
