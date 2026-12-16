# Move 4: Dive Swoop Burst (3 staggered gust bursts punishing stationary archers, 16s CD)
scoreboard players set #drg_cd tm.drg_cd 16
title @a[distance=..96] actionbar {"text":"✦ Rồng Ender bổ nhào! Liên Hoàn Sóng Cánh (×3) — Di chuyển ngay!","color":"#D946EF","bold":true}
playsound minecraft:entity.ender_dragon.growl hostile @a[distance=..96] ~ ~ ~ 2.5 1.15
function trip_monogatari:dragon_addon/dive_lock
schedule function trip_monogatari:dragon_addon/dive_1 14t replace
schedule function trip_monogatari:dragon_addon/dive_2 28t replace
schedule function trip_monogatari:dragon_addon/dive_3 42t replace
