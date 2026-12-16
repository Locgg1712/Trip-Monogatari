# Signature Skill Telegraph (20t) — Warped Mosco — Quái Muỗi Hư Biến [World Boss]: Phun Huyết Tương & Cuồng Huyết
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 20
scoreboard players set @s tm.boss_ai_cd 7
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 5
function trip_monogatari:vfx/warped_mosco/cast_signature
function trip_monogatari:vfx/shared/ring/telegraph {rgb:"[0.06,0.73,0.51]",scale:1.9,y:0.3,r:10.5}
title @a[distance=..28] actionbar [{"text":"⚠ [Phun Huyết Tương & Cuồng Huyết] ","color":"red","bold":true},{"text":"Lùi ra khỏi vòng 10b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
