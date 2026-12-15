scoreboard players set #skill_cd tm.misc 280
scoreboard players set #steps tm.misc 14
scoreboard players set #hit_found tm.misc 0
playsound minecraft:entity.lightning_bolt.impact player @a[distance=..24] ~ ~ ~ 0.75 1.35
execute anchored eyes positioned ^ ^ ^1.0 run function trip_monogatari:character/skill/lightning_ray
