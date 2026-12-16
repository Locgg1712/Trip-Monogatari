# Signature Skill Telegraph (28t) — Tremorzilla — Kaiju Hạt Nhân [World Boss]: Hơi Thở Nguyên Tử & Tan Chảy Hạt Nhân
scoreboard players set @s tm.boss_state 1
scoreboard players set @s tm.boss_cast 28
scoreboard players set @s tm.boss_ai_cd 9
execute if entity @s[tag=tm.phase.3] run scoreboard players set @s tm.boss_ai_cd 7
function trip_monogatari:vfx/tremorzilla/cast_signature
function trip_monogatari:vfx/shared/line/beam_charge {rgb:"[0.22,1.00,0.35]",y:2.0,accent:"minecraft:happy_villager"}
function trip_monogatari:vfx/shared/donut/safe_core {r_in:7.2,r_out:15.5,rgb_out:"[0.22,1.00,0.35]"}
title @a[distance=..28] actionbar [{"text":"⚠ [Hơi Thở Nguyên Tử & Tan Chảy Hạt Nhân] ","color":"red","bold":true},{"text":"Né tia phía trước & vào vùng an toàn (<7b)!","color":"yellow"}]
playsound minecraft:entity.warden.sonic_charge hostile @a[distance=..36] ~ ~ ~ 1.1 0.85
