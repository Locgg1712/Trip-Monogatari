scoreboard players set #skill_cd tm.misc 360
playsound minecraft:entity.breeze.wind_burst player @a[distance=..20] ~ ~ ~ 0.9 1.2
scoreboard players set #steps tm.misc 5
execute anchored eyes positioned ^ ^ ^ run function trip_monogatari:character/skill/wind_step
effect give @s minecraft:speed 2 2 true
effect give @s minecraft:slow_falling 2 0 true
