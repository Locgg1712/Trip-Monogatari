scoreboard players set #skill_cd tm.misc 300
scoreboard players set #steps tm.misc 16
scoreboard players set #hit_found tm.misc 0
playsound minecraft:block.glass.break player @a[distance=..20] ~ ~ ~ 0.85 1.5
execute anchored eyes positioned ^ ^ ^1.0 run function trip_monogatari:character/skill/ice_ray
