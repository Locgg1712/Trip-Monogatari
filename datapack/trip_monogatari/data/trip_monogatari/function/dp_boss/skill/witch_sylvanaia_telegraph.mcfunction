# Signature Skill Telegraph (18t) — Sylvanaia — Tam Muội Băng Thuật [Coven]: Hàn Băng Tế Lễ
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 18
scoreboard players set @s tm.boss_ai_cd 8
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 6
function trip_monogatari:vfx/witch_sylvanaia/cast_signature
function trip_monogatari:vfx/shared/ring/telegraph {rgb:"[0.22,0.74,0.97]",scale:1.9,y:0.3,r:7.8}
title @a[distance=..28] actionbar [{"text":"⚠ [Hàn Băng Tế Lễ] ","color":"red","bold":true},{"text":"Lùi ra khỏi vòng 8b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
