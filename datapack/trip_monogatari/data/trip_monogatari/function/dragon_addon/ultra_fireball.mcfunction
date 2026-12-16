# Move 2: Chainfire Volley (3 staggered dragon fireballs, 14s CD)
scoreboard players set #drg_cd tm.drg_cd 14
title @a[distance=..96] actionbar {"text":"✦ Rồng Ender khạc Loạt Cầu Lửa Hư Không (×3)!","color":"#E879F9","bold":true}
playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..96] ~ ~ ~ 2.5 0.78
schedule function trip_monogatari:dragon_addon/fireball_1 10t replace
schedule function trip_monogatari:dragon_addon/fireball_2 22t replace
schedule function trip_monogatari:dragon_addon/fireball_3 34t replace
