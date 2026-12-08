# Compute exact bounding box [min_x..max_x, min_z..max_z] of the 12 socketed Eye displays
scoreboard players set #min_x tm.misc 2147483647
scoreboard players set #max_x tm.misc -2147483648
scoreboard players set #min_z tm.misc 2147483647
scoreboard players set #max_z tm.misc -2147483648
execute store result score #portal_y tm.misc run data get entity @s Pos[1] 1

execute as @e[type=minecraft:item_display,tag=tm.socketed_eye,distance=..9] run function trip_monogatari:end_remastered/portal/collect_bounds

# Verify exact 5x5 frame ring (max - min == 4)
scoreboard players operation #dx tm.misc = #max_x tm.misc
scoreboard players operation #dx tm.misc -= #min_x tm.misc
scoreboard players operation #dz tm.misc = #max_z tm.misc
scoreboard players operation #dz tm.misc -= #min_z tm.misc

# Exact center block of the 3x3 portal = (min_x + 2, y, min_z + 2)
scoreboard players operation #cx tm.misc = #min_x tm.misc
scoreboard players add #cx tm.misc 2
scoreboard players operation #cz tm.misc = #min_z tm.misc
scoreboard players add #cz tm.misc 2

execute store result storage trip_monogatari:portal cx int 1 run scoreboard players get #cx tm.misc
execute store result storage trip_monogatari:portal cy int 1 run scoreboard players get #portal_y tm.misc
execute store result storage trip_monogatari:portal cz int 1 run scoreboard players get #cz tm.misc

execute if score #dx tm.misc matches 4 if score #dz tm.misc matches 4 run function trip_monogatari:end_remastered/portal/launch_stellarity_macro with storage trip_monogatari:portal

tellraw @a [{"text":"✦ ","color":"light_purple","bold":true},{"selector":"@p[tag=tm.acting_player]","color":"gold","bold":true},{"text":" đã lắp đủ 12 Mắt Ender 3D — Nghi thức khai mở Cổng The End (Stellarity) bắt đầu!","color":"light_purple"}]
