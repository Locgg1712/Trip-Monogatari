# Return path from Tideborn Warden back to Nymara
execute if score @s tm.sr_trial_id matches 2 run function trip_monogatari:spirit_realm/trials/cleanup_player
execute as @n[type=minecraft:interaction,tag=tm.spirit_npc.water,distance=..64] at @s run tp @p[distance=..68] ~-3 ~ ~ facing entity @s eyes
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.7 1.25
tellraw @s [{"text":"[Tideborn Warden] ","color":"#6EE7F8","bold":true},{"text":"Lối về Moonwell đã mở. Hãy tiến lại trò chuyện với Nymara.","color":"white"}]
