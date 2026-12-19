execute unless score #w2_titles tm.cfg matches 1 run return 0
execute if entity @s[tag=tm.titles_off] run return 0
execute if score @s tm.w2_title_cd matches 1.. run return 0
execute if entity @e[type=minecraft:marker,tag=tm.dp_boss_root,distance=..56] run return 0
scoreboard players set #cur_reg tm.misc 0
execute if predicate trip_monogatari:mod_wave2/dim_spirit_realm run scoreboard players set #cur_reg tm.misc 23
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_nether run scoreboard players set #cur_reg tm.misc 21
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_end run scoreboard players set #cur_reg tm.misc 22
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_deep_dark run scoreboard players set #cur_reg tm.misc 1
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_lush_caves run scoreboard players set #cur_reg tm.misc 2
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_cherry run scoreboard players set #cur_reg tm.misc 3
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_mushroom run scoreboard players set #cur_reg tm.misc 4
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_dark_forest run scoreboard players set #cur_reg tm.misc 5
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_swamp run scoreboard players set #cur_reg tm.misc 6
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_badlands run scoreboard players set #cur_reg tm.misc 7
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_desert run scoreboard players set #cur_reg tm.misc 8
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_jungle run scoreboard players set #cur_reg tm.misc 9
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_savanna run scoreboard players set #cur_reg tm.misc 10
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_peaks run scoreboard players set #cur_reg tm.misc 11
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_snowy run scoreboard players set #cur_reg tm.misc 12
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_taiga run scoreboard players set #cur_reg tm.misc 13
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_deep_ocean run scoreboard players set #cur_reg tm.misc 14
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_ocean run scoreboard players set #cur_reg tm.misc 15
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_forest run scoreboard players set #cur_reg tm.misc 16
execute if score #cur_reg tm.misc matches 0 if predicate trip_monogatari:dim/is_overworld if predicate trip_monogatari:mod_wave2/reg_plains run scoreboard players set #cur_reg tm.misc 17
execute if score #cur_reg tm.misc matches 0 run return 0
execute if score #cur_reg tm.misc = @s tm.w2_region run return 0
scoreboard players operation @s tm.w2_region = #cur_reg tm.misc
scoreboard players set @s tm.w2_title_cd 12
function trip_monogatari:mod_wave2/titles/show_region
