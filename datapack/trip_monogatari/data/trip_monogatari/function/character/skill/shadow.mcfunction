scoreboard players set #skill_cd tm.misc 400
particle minecraft:large_smoke ~ ~1.0 ~ 0.35 0.5 0.35 0.03 16
playsound minecraft:entity.enderman.teleport player @a[distance=..20] ~ ~ ~ 0.9 0.8
scoreboard players set #steps tm.misc 7
execute anchored eyes positioned ^ ^ ^ run function trip_monogatari:character/skill/shadow_step
execute at @s run particle minecraft:portal ~ ~1.0 ~ 0.4 0.6 0.4 0.1 24
