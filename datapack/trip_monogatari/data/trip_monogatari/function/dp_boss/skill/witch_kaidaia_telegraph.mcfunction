# Signature Skill Telegraph (20t) — Kaidaia — Trưởng Tỷ Phù Thủy [Coven]: Nghi Lễ Ngũ Mang Tinh
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 20
scoreboard players set @s tm.boss_ai_cd 8
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 6
function trip_monogatari:vfx/witch_kaidaia/cast_signature
function trip_monogatari:vfx/shared/donut/safe_core {r_in:4.5,r_out:10.5,rgb_out:"[0.66,0.33,0.97]"}
title @a[distance=..28] actionbar [{"text":"⚠ [Nghi Lễ Ngũ Mang Tinh] ","color":"red","bold":true},{"text":"Chạy vào lõi an toàn (<4b) hoặc lùi >10b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
