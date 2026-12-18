# Smart Element Focus Dispatch (respects user-configured tm.skill_mode: 0=Pinned Slot, 1=Avatar Stance, 2=Sneak-Cycle)
execute unless score @s tm.elem_id matches 1..4 run return run dialog show @s trip_monogatari:element_skill_config
execute unless score @s tm.skill_slot matches 1..3 run scoreboard players set @s tm.skill_slot 1
execute if score @s tm.skill_mode matches 2 if predicate trip_monogatari:ability/is_sneaking run scoreboard players add @s tm.skill_slot 1
execute if score @s tm.skill_mode matches 2 if predicate trip_monogatari:ability/is_sneaking if score @s tm.skill_slot matches 4.. run scoreboard players set @s tm.skill_slot 1
execute if score @s tm.skill_mode matches 2 if predicate trip_monogatari:ability/is_sneaking run playsound minecraft:ui.button.click player @s ~ ~ ~ 0.6 1.4
execute if score @s tm.skill_mode matches 2 if predicate trip_monogatari:ability/is_sneaking run return run function trip_monogatari:survival/hud/render_actionbar
execute if score @s tm.skill_mode matches 1 run scoreboard players set #cast_s tm.misc 1
execute if score @s tm.skill_mode matches 1 if predicate trip_monogatari:ability/is_sneaking run scoreboard players set #cast_s tm.misc 2
execute if score @s tm.skill_mode matches 1 if predicate trip_monogatari:ability/is_sprinting run scoreboard players set #cast_s tm.misc 3
execute if score @s tm.skill_mode matches 1 run return run function trip_monogatari:ability/cast_slot
execute unless score @s tm.skill_mode matches 1..2 if predicate trip_monogatari:ability/is_sneaking run return run dialog show @s trip_monogatari:element_skill_config
scoreboard players operation #cast_s tm.misc = @s tm.skill_slot
function trip_monogatari:ability/cast_slot
