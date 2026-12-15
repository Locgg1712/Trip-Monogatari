# Canonical Datapack Boss Drop — Blighted Marrow (co-op safe, 450 EXP)
execute as @a[distance=..48,gamemode=survival] run loot give @s loot trip_monogatari:boss_drop/blighted_marrow
execute as @a[distance=..48,gamemode=survival] run xp add @s 450 points
execute unless entity @a[distance=..48,gamemode=survival] run loot spawn ~ ~0.5 ~ loot trip_monogatari:boss_drop/blighted_marrow
playsound minecraft:ui.toast.challenge_complete player @a[distance=..48] ~ ~ ~ 0.9 1.15
particle minecraft:totem_of_undying ~ ~1.2 ~ 0.8 0.8 0.8 0.18 45 force
tellraw @a[distance=..48] [{"text":"✦ [CHIẾN LỢI PHẨM BOSS] ","color":"gold","bold":true},{"text":"Đã phát phần thưởng & 450 EXP hạ gục ","color":"gray"},{"text":"Blighted Marrow","color":"yellow","bold":true},{"text":"!","color":"green"}]
