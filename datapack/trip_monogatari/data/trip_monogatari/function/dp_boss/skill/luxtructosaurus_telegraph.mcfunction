# Signature Skill Telegraph (28t) — Luxtructosaurus — Bạo Chúa Dung Nham [World Boss]: Đại Hồng Thủy Dung Nham
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 28
scoreboard players set @s tm.boss_ai_cd 9
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 7
function trip_monogatari:vfx/luxtructosaurus/cast_signature
function trip_monogatari:vfx/shared/ring/telegraph {rgb:"[1.00,0.42,0.05]",scale:1.9,y:0.3,r:14.0}
title @a[distance=..28] actionbar [{"text":"⚠ [Đại Hồng Thủy Dung Nham] ","color":"red","bold":true},{"text":"Lùi ra khỏi vòng 14b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
