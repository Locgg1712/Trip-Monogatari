# Signature Skill Telegraph (20t) — Mega Knight [Raid Boss]: Cú Nhảy Địa Chấn
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 20
scoreboard players set @s tm.boss_ai_cd 8
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 6
function trip_monogatari:vfx/mega_knight/cast_signature
function trip_monogatari:vfx/shared/ring/telegraph {rgb:"[0.96,0.62,0.04]",scale:1.9,y:0.3,r:8.5}
title @a[distance=..28] actionbar [{"text":"⚠ [Cú Nhảy Địa Chấn] ","color":"red","bold":true},{"text":"Lùi ra khỏi vòng 8b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
