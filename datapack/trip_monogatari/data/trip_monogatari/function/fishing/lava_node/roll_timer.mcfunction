tag @s remove tm.lava_node_init
tag @s remove tm.lava_bite_ready
scoreboard players set @s tm.lava_window 0
# Base wait: 130..250 ticks (6.5s - 12.5s), reduced by 28 ticks per Lure level (min 75 ticks)
execute store result score @s tm.lava_timer run random value 130..250
scoreboard players set #lure tm.misc 0
execute store result score #lure tm.misc run data get entity @p[distance=..32,predicate=trip_monogatari:dim/is_nether] SelectedItem.components."minecraft:enchantments"."minecraft:lure" 1
scoreboard players set #lure_step tm.misc 28
scoreboard players operation #lure tm.misc *= #lure_step tm.misc
scoreboard players operation @s tm.lava_timer -= #lure tm.misc
execute if score @s tm.lava_timer matches ..74 run scoreboard players set @s tm.lava_timer 75
# Pick random 360-degree approach yaw for the swimming lava fish trail
execute store result entity @s Rotation[0] float 1 run random value 0..359
