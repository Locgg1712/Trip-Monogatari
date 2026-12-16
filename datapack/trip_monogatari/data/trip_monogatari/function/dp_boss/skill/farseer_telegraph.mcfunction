# Signature Skill Telegraph (20t) — Farseer — Kẻ Thấy Tương Lai [Mini-Boss]: Tia Tâm Linh & Vỡ Tâm Trí
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 20
scoreboard players set @s tm.boss_ai_cd 8
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 6
function trip_monogatari:vfx/farseer/cast_signature
function trip_monogatari:vfx/shared/line/beam_charge {rgb:"[0.75,0.52,0.99]",y:2.0,accent:"minecraft:end_rod"}
function trip_monogatari:vfx/shared/donut/safe_core {r_in:4.0,r_out:11.0,rgb_out:"[0.75,0.52,0.99]"}
title @a[distance=..28] actionbar [{"text":"⚠ [Tia Tâm Linh & Vỡ Tâm Trí] ","color":"red","bold":true},{"text":"Né tia phía trước & vào vùng an toàn (<4b)!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
