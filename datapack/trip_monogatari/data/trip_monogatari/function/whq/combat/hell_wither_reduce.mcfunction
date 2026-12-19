execute unless data entity @s active_effects[{id:"minecraft:wither"}] run scoreboard players set @s tm.whq_wither_seen 0
execute unless data entity @s active_effects[{id:"minecraft:wither"}] run return 0
execute store result score #w_dur tm.misc run data get entity @s active_effects[{id:"minecraft:wither"}].duration 1
execute unless score #w_dur tm.misc matches 40.. run return 0
execute unless score #w_dur tm.misc > @s tm.whq_wither_seen run return 0
execute store result score #w_amp tm.misc run data get entity @s active_effects[{id:"minecraft:wither"}].amplifier 1
scoreboard players set #c90 tm.misc 90
scoreboard players set #c100 tm.misc 100
scoreboard players set #c20 tm.misc 20
scoreboard players operation #new_t tm.misc = #w_dur tm.misc
scoreboard players operation #new_t tm.misc *= #c90 tm.misc
scoreboard players operation #new_t tm.misc /= #c100 tm.misc
scoreboard players operation #new_s tm.misc = #new_t tm.misc
scoreboard players operation #new_s tm.misc /= #c20 tm.misc
execute if score #new_s tm.misc matches ..0 run scoreboard players set #new_s tm.misc 1
scoreboard players operation @s tm.whq_wither_seen = #new_s tm.misc
scoreboard players operation @s tm.whq_wither_seen *= #c20 tm.misc
execute store result storage trip_monogatari:whq wither.secs int 1 run scoreboard players get #new_s tm.misc
execute store result storage trip_monogatari:whq wither.amp int 1 run scoreboard players get #w_amp tm.misc
function trip_monogatari:whq/combat/apply_wither_macro with storage trip_monogatari:whq wither
