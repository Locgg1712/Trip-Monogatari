execute unless score @s tm.elem_id matches 1..4 run return 0
execute if entity @s[gamemode=spectator] run return 0
execute if score @s tm.sr_trial_id matches 1..4 run return 0
execute if score @s tm.b_fired_t matches 1.. run return 0
scoreboard players set @s tm.b_fired_t 2
function trip_monogatari:ability/cast_slot
execute unless entity @s[tag=tm.hud_off] unless score @s tm.hud_alert_cd matches 1.. run function trip_monogatari:survival/hud/render_actionbar
