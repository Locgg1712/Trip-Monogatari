# Signature Skill Telegraph (22t) — The Forsaken — Quỷ Mù Bóng Tối [Dungeon Boss]: Sóng Âm Hư Không
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 22
scoreboard players set @s tm.boss_ai_cd 7
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 5
function trip_monogatari:vfx/forsaken/cast_signature
function trip_monogatari:vfx/shared/donut/safe_core {r_in:5.0,r_out:13.0,rgb_out:"[0.39,0.40,0.95]"}
title @a[distance=..28] actionbar [{"text":"⚠ [Sóng Âm Hư Không] ","color":"red","bold":true},{"text":"Chạy vào lõi an toàn (<5b) hoặc lùi >13b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
