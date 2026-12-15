scoreboard players set #skill_cd tm.misc 440
effect give @s minecraft:absorption 6 1 true
effect give @s minecraft:resistance 2 0 true
particle minecraft:block{block_state:"minecraft:deepslate"} ~ ~1.0 ~ 0.8 0.5 0.8 0.05 30
playsound minecraft:block.deepslate.break player @a[distance=..20] ~ ~ ~ 1.0 0.75
