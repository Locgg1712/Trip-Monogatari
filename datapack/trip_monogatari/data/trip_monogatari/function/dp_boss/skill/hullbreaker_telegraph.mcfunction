# Signature Skill Telegraph (24t) — Hullbreaker — Thủy Quái Vực Sâu [World Boss]: Xoáy Nước & Áp Suất Vực Thẳm
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 24
scoreboard players set @s tm.boss_ai_cd 8
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 6
function trip_monogatari:vfx/hullbreaker/cast_signature
function trip_monogatari:vfx/shared/donut/safe_core {r_in:5.5,r_out:14.0,rgb_out:"[0.02,0.71,0.83]"}
title @a[distance=..28] actionbar [{"text":"⚠ [Xoáy Nước & Áp Suất Vực Thẳm] ","color":"red","bold":true},{"text":"Chạy vào lõi an toàn (<6b) hoặc lùi >14b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
