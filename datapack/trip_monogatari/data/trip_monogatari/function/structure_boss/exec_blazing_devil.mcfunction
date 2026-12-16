scoreboard players set #g_spawned tm.misc 1
particle minecraft:soul_fire_flame ~ ~1 ~ 1.0 1.0 1.0 0.12 45 force
playsound minecraft:entity.elder_guardian.curse hostile @a[distance=..48] ~ ~ ~ 1.0 0.8
execute if score #boss_backend tm.cfg matches 1 run function trip_monogatari:dp_boss/spawn/blazing_devil
execute unless score #boss_backend tm.cfg matches 1 run summon minecraft:marker ~ ~ ~ {Tags:["tm.spawn_boss","tm.spawn.TRIP_BOSS_BLAZING_DEVIL"]}
tellraw @a[distance=..48] [{"text":"⚠ [THỦ HỘ CÔNG TRÌNH] ","color":"red","bold":true},{"text":"Blazing Devil — Ác Quỷ Rực Cháy","color":"#EA580C","bold":true},{"text":" đã thức tỉnh và đang canh giữ công trình này!","color":"gray"}]
