advancement revoke @s only trip_monogatari:event/whq_on_hurt
execute store result score #now tm.misc run time query gametime
scoreboard players operation @s tm.last_hurt = #now tm.misc
execute if predicate trip_monogatari:whq/full_quartz if score @s tm.cc_stacks matches ..2 run scoreboard players add @s tm.cc_stacks 1
execute if predicate trip_monogatari:whq/full_quartz run scoreboard players operation @s tm.cc_exp = #now tm.misc
execute if predicate trip_monogatari:whq/full_quartz run scoreboard players add @s tm.cc_exp 120
execute if predicate trip_monogatari:whq/full_quartz if score @s tm.cc_stacks matches 3 run title @s actionbar [{"text":"✦ Crystal Charge: 3/3 — Đòn đánh tiếp tạo Prismatic Pulse!","color":"#E879F9","bold":true}]
execute if predicate trip_monogatari:whq/full_quartz if score @s tm.cc_stacks matches 3 run scoreboard players set @s tm.hud_alert_cd 2
