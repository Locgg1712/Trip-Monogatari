# Always usable even during Lunar Eclipse (Addendum B: keep basic defensive skill!)
scoreboard players set #req_el tm.b_ok 2
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 2
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier

scoreboard players set @s tm.cd_b2 400
scoreboard players set @s tm.b_wshield_t 100
execute if score #el_boost tm.b_mod matches 1 run scoreboard players set @s tm.b_wshield_t 120
# Resistance II (40% reduction — finite mitigation, NOT invincible!)
effect give @s minecraft:resistance 5 1 true
playsound minecraft:block.conduit.activate player @a[distance=..16] ~ ~ ~ 0.9 1.25
title @s actionbar {"text":"💧 Water Shield kích hoạt (5s — Giảm sát thương & chặn đạn)","color":"#70DCEB"}
scoreboard players set @s tm.hud_alert_cd 2
