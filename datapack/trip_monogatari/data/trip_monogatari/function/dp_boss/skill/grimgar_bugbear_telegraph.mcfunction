# Signature Skill Telegraph (18t) — Grimgar — Chiến Tướng Hung Tàn [Dungeon Boss]: Đập Khe Nứt Cuồng Nộ
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 18
scoreboard players set @s tm.boss_ai_cd 7
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 5
function trip_monogatari:vfx/grimgar_bugbear/cast_signature
function trip_monogatari:vfx/shared/line/beam_charge {rgb:"[0.85,0.47,0.02]",y:1.2,accent:"minecraft:campfire_cosy_smoke"}
function trip_monogatari:vfx/shared/ring/telegraph {rgb:"[0.85,0.47,0.02]",scale:1.9,y:0.3,r:7.8}
title @a[distance=..28] actionbar [{"text":"⚠ [Đập Khe Nứt Cuồng Nộ] ","color":"red","bold":true},{"text":"Né đường thẳng & vòng 8b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
