# Signature Skill Telegraph (22t) — Redstone Golem [Raid Boss]: Quá Tải Lõi Redstone
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 22
scoreboard players set @s tm.boss_ai_cd 8
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 6
function trip_monogatari:vfx/redstone_golem/cast_signature
function trip_monogatari:vfx/shared/donut/safe_core {r_in:5.0,r_out:12.5,rgb_out:"[0.94,0.27,0.27]"}
title @a[distance=..28] actionbar [{"text":"⚠ [Quá Tải Lõi Redstone] ","color":"red","bold":true},{"text":"Chạy vào lõi an toàn (<5b) hoặc lùi >12b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
