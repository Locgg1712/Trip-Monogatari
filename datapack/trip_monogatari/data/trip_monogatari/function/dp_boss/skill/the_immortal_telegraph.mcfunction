# Signature Skill Telegraph (20t) — The Immortal [Dungeon Boss]: Sóng Bất Tử Phylactery
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 20
scoreboard players set @s tm.boss_ai_cd 8
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 6
function trip_monogatari:vfx/the_immortal/cast_signature
function trip_monogatari:vfx/shared/donut/safe_core {r_in:4.5,r_out:11.5,rgb_out:"[0.29,0.87,0.50]"}
title @a[distance=..28] actionbar [{"text":"⚠ [Sóng Bất Tử Phylactery] ","color":"red","bold":true},{"text":"Chạy vào lõi an toàn (<4b) hoặc lùi >12b!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
