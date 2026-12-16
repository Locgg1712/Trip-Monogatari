scoreboard players set #req_el tm.b_ok 1
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 3
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/element_event_modifier
execute if score #el_sealed tm.b_mod matches 1 run return 0
execute unless predicate trip_monogatari:ability/is_sneaking run title @s actionbar {"text":"🔥 Hãy giữ Sneak + đứng yên để tụ lực Dragon's Breath!","color":"gold"}
execute unless predicate trip_monogatari:ability/is_sneaking run scoreboard players set @s tm.hud_alert_cd 2
execute unless predicate trip_monogatari:ability/is_sneaking run return 0

execute store result score @s tm.b_x run data get entity @s Pos[0] 1
execute store result score @s tm.b_z run data get entity @s Pos[2] 1
scoreboard players set @s tm.b_charge 20
playsound minecraft:entity.ender_dragon.growl player @a[distance=..20] ~ ~ ~ 0.6 1.4
title @s actionbar {"text":"🔥 Đang tụ lực Dragon's Breath... (Đứng yên!)","color":"#FFD45A","bold":true}
scoreboard players set @s tm.hud_alert_cd 2
