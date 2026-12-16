# Signature Skill Telegraph (24t) — Void Worm — Cự Xà Hư Vô [World Boss]: Tia Hư Vô & Sụp Đổ Khe Nứt
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 24
scoreboard players set @s tm.boss_ai_cd 8
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 6
function trip_monogatari:vfx/void_worm/cast_signature
function trip_monogatari:vfx/shared/line/beam_charge {rgb:"[0.68,0.24,1.00]",y:2.0,accent:"minecraft:portal"}
function trip_monogatari:vfx/shared/donut/safe_core {r_in:5.5,r_out:14.5,rgb_out:"[0.68,0.24,1.00]"}
title @a[distance=..28] actionbar [{"text":"⚠ [Tia Hư Vô & Sụp Đổ Khe Nứt] ","color":"red","bold":true},{"text":"Né tia phía trước & vào vùng an toàn (<6b)!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
