# Return path from Ignis Warden back to Eternal Flame
execute if score @s tm.sr_trial_id matches 1 run function trip_monogatari:spirit_realm/trials/cleanup_player
execute at @n[type=minecraft:interaction,tag=tm.spirit_npc.fire,distance=..64] run tp @s ~-3 ~ ~ facing ~ ~1 ~
playsound minecraft:block.bell.resonate player @s ~ ~ ~ 0.7 1.25
tellraw @s [{"text":"[Ignis Warden] ","color":"#FF9638","bold":true},{"text":"Lối về Ember Altar đã mở. Hãy tiến lại trò chuyện với Eternal Flame.","color":"white"}]
