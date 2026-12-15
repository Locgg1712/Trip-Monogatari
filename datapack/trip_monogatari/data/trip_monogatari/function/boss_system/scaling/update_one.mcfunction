# Record initial base max_health once on first tick
execute unless score @s tm.boss_base_hp matches 1.. store result score @s tm.boss_base_hp run attribute @s minecraft:max_health base get 1
# Count nearby survival players within 48b and enforce high-water mark (1..10)
scoreboard players set #near_p tm.misc 0
execute as @a[distance=..48,gamemode=survival] run scoreboard players add #near_p tm.misc 1
execute if score #near_p tm.misc matches 0 run scoreboard players set #near_p tm.misc 1
execute if score #near_p tm.misc matches 11.. run scoreboard players set #near_p tm.misc 10
execute unless score @s tm.boss_peak matches 1.. run scoreboard players operation @s tm.boss_peak = #near_p tm.misc
execute if score #near_p tm.misc > @s tm.boss_peak run scoreboard players operation @s tm.boss_peak = #near_p tm.misc
execute if score @s tm.boss_scaled_n = @s tm.boss_peak run return 0
scoreboard players operation @s tm.boss_scaled_n = @s tm.boss_peak
scoreboard players set #mult tm.misc 1000
execute if entity @s[tag=tm.tier.mini] run function trip_monogatari:boss_system/scaling/lut_mini
execute if entity @s[tag=tm.tier.dungeon] run function trip_monogatari:boss_system/scaling/lut_dungeon
execute if entity @s[tag=tm.tier.raid] run function trip_monogatari:boss_system/scaling/lut_raid
execute if entity @s[tag=tm.tier.world] run function trip_monogatari:boss_system/scaling/lut_world
execute store result score #cur_hp tm.misc run data get entity @s Health 100
execute store result score #old_max tm.misc run attribute @s minecraft:max_health base get 1
execute if score #old_max tm.misc matches ..0 run scoreboard players set #old_max tm.misc 1
scoreboard players operation #hp_pct tm.misc = #cur_hp tm.misc
scoreboard players operation #hp_pct tm.misc /= #old_max tm.misc
scoreboard players set #c1000 tm.misc 1000
scoreboard players operation #new_max tm.misc = @s tm.boss_base_hp
scoreboard players operation #new_max tm.misc *= #mult tm.misc
scoreboard players operation #new_max tm.misc /= #c1000 tm.misc
scoreboard players set #c100 tm.misc 100
scoreboard players operation #new_hp tm.misc = #new_max tm.misc
scoreboard players operation #new_hp tm.misc *= #hp_pct tm.misc
scoreboard players operation #new_hp tm.misc /= #c100 tm.misc
execute if score #new_hp tm.misc matches ..0 run scoreboard players set #new_hp tm.misc 1
data modify storage trip_monogatari:temp boss_scale set value {}
execute store result storage trip_monogatari:temp boss_scale.max int 1 run scoreboard players get #new_max tm.misc
execute store result storage trip_monogatari:temp boss_scale.hp float 1.0 run scoreboard players get #new_hp tm.misc
function trip_monogatari:boss_system/scaling/apply_macro with storage trip_monogatari:temp boss_scale
