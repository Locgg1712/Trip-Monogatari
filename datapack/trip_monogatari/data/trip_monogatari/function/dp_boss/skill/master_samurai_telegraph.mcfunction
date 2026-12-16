# Signature Skill Telegraph (20t) — Shogun — Kiếm Thánh [Raid Boss]: Cư Hợp Trảm & Huyết Bão Kiếm
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 20
scoreboard players set @s tm.boss_ai_cd 7
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 5
function trip_monogatari:vfx/master_samurai/cast_signature
function trip_monogatari:vfx/shared/ring/telegraph {rgb:"[0.98,0.20,0.25]",scale:1.9,y:0.3,r:10.0}
title @a[distance=..28] actionbar [{"text":"⚠ [Cư Hợp Trảm & Huyết Bão Kiếm] ","color":"red","bold":true},{"text":"Lùi ra khỏi vòng 10b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
