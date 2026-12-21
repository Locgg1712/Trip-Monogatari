# Return path from Gale Sentinel back to Zephyra
execute if score @s tm.sr_trial_id matches 3 run function trip_monogatari:spirit_realm/trials/cleanup_player
execute at @n[type=minecraft:interaction,tag=tm.spirit_npc.air,distance=..64] run tp @s ~-3 ~ ~ facing ~ ~1 ~
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.7 1.25
tellraw @s [{"text":"[Gale Sentinel] ","color":"#C8FFF2","bold":true},{"text":"Lối về Eye of the Gale đã mở. Hãy tiến lại trò chuyện với Zephyra.","color":"white"}]
