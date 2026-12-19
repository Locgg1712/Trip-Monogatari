scoreboard players set #g_spawned tm.misc 1
particle minecraft:soul_fire_flame ~ ~1 ~ 1.0 1.0 1.0 0.12 45 force
playsound minecraft:entity.elder_guardian.curse hostile @a[distance=..48] ~ ~ ~ 1.0 0.8
function trip_monogatari:dp_boss/spawn/mimic
tellraw @a[distance=..48] [{"text":"⚠ [THỦ HỘ CÔNG TRÌNH] ","color":"red","bold":true},{"text":"Mimic — Rương Quái Ăn Thịt","color":"#F59E0B","bold":true},{"text":" đã thức tỉnh và đang canh giữ công trình này!","color":"gray"}]
