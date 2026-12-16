# Signature Skill Telegraph (16t) — Mimic — Rương Ăn Thịt [Mini-Boss]: Cú Đớp Nhảy Vồ
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 16
scoreboard players set @s tm.boss_ai_cd 7
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 5
function trip_monogatari:vfx/mimic/cast_signature
function trip_monogatari:vfx/shared/ring/telegraph {rgb:"[0.96,0.62,0.04]",scale:1.9,y:0.3,r:6.2}
title @a[distance=..28] actionbar [{"text":"⚠ [Cú Đớp Nhảy Vồ] ","color":"red","bold":true},{"text":"Lùi ra khỏi vòng 6b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
