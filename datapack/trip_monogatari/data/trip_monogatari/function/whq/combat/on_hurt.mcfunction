advancement revoke @s only trip_monogatari:event/whq_on_hurt
execute store result score #now tm.misc run time query gametime
function trip_monogatari:whq/combat/sync_sets
scoreboard players operation @s tm.last_hurt = #now tm.misc
execute if score @s tm.whq_h matches 2.. run function trip_monogatari:whq/combat/hell_wither_reduce
execute unless score @s tm.whq_q matches 2.. run return 0
execute if score #now tm.misc < @s tm.cc_icd run return 0
scoreboard players set #cc_cap tm.misc 2
execute if score @s tm.whq_q matches 4 run scoreboard players set #cc_cap tm.misc 3
scoreboard players operation @s tm.cc_icd = #now tm.misc
scoreboard players add @s tm.cc_icd 20
scoreboard players operation @s tm.cc_exp = #now tm.misc
scoreboard players add @s tm.cc_exp 120
execute if score @s tm.cc_stacks < #cc_cap tm.misc run scoreboard players add @s tm.cc_stacks 1
execute if score @s tm.whq_q matches 4 if score @s tm.cc_stacks matches 3 run title @s actionbar [{"text":"✦ Crystal Charge: 3/3 — Đòn đánh tiếp tạo Prismatic Pulse!","color":"#E879F9","bold":true}]
execute if score @s tm.whq_q matches 4 if score @s tm.cc_stacks matches 3 run scoreboard players set @s tm.hud_alert_cd 2
