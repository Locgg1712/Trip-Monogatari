# Signature Skill Telegraph (16t) — Malificaia — Nhị Tỷ Hỏa Nguyền [Coven]: Huyết Hỏa Nguyền
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 16
scoreboard players set @s tm.boss_ai_cd 7
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 5
function trip_monogatari:vfx/witch_malificaia/cast_signature
function trip_monogatari:vfx/shared/ring/telegraph {rgb:"[0.94,0.27,0.27]",scale:1.9,y:0.3,r:7.0}
title @a[distance=..28] actionbar [{"text":"⚠ [Huyết Hỏa Nguyền] ","color":"red","bold":true},{"text":"Lùi ra khỏi vòng 7b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
