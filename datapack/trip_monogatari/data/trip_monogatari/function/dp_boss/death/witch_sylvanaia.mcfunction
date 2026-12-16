# Boss Death Handler — Sylvanaia — Tam Muội Băng Thuật [Coven]
particle minecraft:explosion_emitter ~ ~1.5 ~ 0.6 0.6 0.6 0.1 2 force @a[distance=..64]
playsound minecraft:entity.wither.death hostile @a[distance=..64] ~ ~ ~ 1.2 0.9
effect give @e[type=minecraft:witch,tag=tm.dp_boss_core,distance=..28] minecraft:strength 15 1 true
effect give @e[type=minecraft:witch,tag=tm.dp_boss_core,distance=..28] minecraft:speed 15 1 true
tellraw @a[distance=..48] [{"text":"✦ [COVEN VENGEANCE] ","color":"dark_purple","bold":true},{"text":"Một chị em Phù Thủy đã ngã xuống — những người còn lại nổi giận!","color":"light_purple"}]
