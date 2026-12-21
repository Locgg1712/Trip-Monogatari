# Return path from Rootwarden back to Terrava
execute if score @s tm.sr_trial_id matches 4 run function trip_monogatari:spirit_realm/trials/cleanup_player
execute at @n[type=minecraft:interaction,tag=tm.spirit_npc.earth,distance=..64] run tp @s ~-3 ~ ~ facing ~ ~1 ~
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.7 1.25
tellraw @s [{"text":"[Rootwarden] ","color":"#86EFAC","bold":true},{"text":"Lối về The Deep Foundation đã mở. Hãy tiến lại trò chuyện với Terrava.","color":"white"}]
