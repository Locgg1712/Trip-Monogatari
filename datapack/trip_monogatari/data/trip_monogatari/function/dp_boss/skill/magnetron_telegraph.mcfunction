# Signature Skill Telegraph (18t) — Magnetron — Người Máy Từ Trường [Mini-Boss]: Xung Cực Từ Trường
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 18
scoreboard players set @s tm.boss_ai_cd 7
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 5
function trip_monogatari:vfx/magnetron/cast_signature
function trip_monogatari:vfx/shared/ring/telegraph {rgb:"[0.22,0.74,0.97]",scale:1.9,y:0.3,r:9.0}
title @a[distance=..28] actionbar [{"text":"⚠ [Xung Cực Từ Trường] ","color":"red","bold":true},{"text":"Lùi ra khỏi vòng 9b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
