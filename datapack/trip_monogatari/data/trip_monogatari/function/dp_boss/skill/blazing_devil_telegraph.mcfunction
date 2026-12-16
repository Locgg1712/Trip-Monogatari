# Signature Skill Telegraph (20t) — Blazing Devil — Ác Quỷ Địa Ngục [Dungeon Boss]: Đinh Ba Địa Ngục & Hỏa Bạo
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 20
scoreboard players set @s tm.boss_ai_cd 7
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 5
function trip_monogatari:vfx/blazing_devil/cast_signature
function trip_monogatari:vfx/shared/donut/safe_core {r_in:4.5,r_out:12.0,rgb_out:"[0.92,0.35,0.05]"}
title @a[distance=..28] actionbar [{"text":"⚠ [Đinh Ba Địa Ngục & Hỏa Bạo] ","color":"red","bold":true},{"text":"Chạy vào lõi an toàn (<4b) hoặc lùi >12b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
