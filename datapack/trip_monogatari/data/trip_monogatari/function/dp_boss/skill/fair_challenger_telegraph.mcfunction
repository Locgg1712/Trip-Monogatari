# Signature Skill Telegraph (16t) — Fair Challenger — Vị Vua Sa Ngã [Mini-Boss]: Kiếm Phán Quyết Hoàng Gia
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 16
scoreboard players set @s tm.boss_ai_cd 7
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 5
function trip_monogatari:vfx/fair_challenger/cast_signature
function trip_monogatari:vfx/shared/ring/telegraph {rgb:"[0.42,0.89,1.00]",scale:1.9,y:0.3,r:7.2}
title @a[distance=..28] actionbar [{"text":"⚠ [Kiếm Phán Quyết Hoàng Gia] ","color":"red","bold":true},{"text":"Lùi ra khỏi vòng 7b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
