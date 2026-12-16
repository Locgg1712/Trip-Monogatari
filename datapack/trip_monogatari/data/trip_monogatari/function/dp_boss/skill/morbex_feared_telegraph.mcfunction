# Signature Skill Telegraph (20t) — Morbex — Tử Linh Pháp Sư [Dungeon Boss]: Gặt Hồn Tử Linh
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 20
scoreboard players set @s tm.boss_ai_cd 8
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 6
function trip_monogatari:vfx/morbex_feared/cast_signature
function trip_monogatari:vfx/shared/ring/telegraph {rgb:"[0.58,0.20,0.92]",scale:1.9,y:0.3,r:10.0}
title @a[distance=..28] actionbar [{"text":"⚠ [Gặt Hồn Tử Linh] ","color":"red","bold":true},{"text":"Lùi ra khỏi vòng 10b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
