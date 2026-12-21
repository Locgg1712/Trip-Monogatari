execute unless entity @n[type=minecraft:interaction,tag=tm.spirit_npc.water,distance=..64] run return run tellraw @s {"text":"Chưa tìm thấy sân hộ vệ. Hãy đến đền mới hoặc chờ khu vực tải xong.","color":"yellow"}
execute at @n[type=minecraft:interaction,tag=tm.spirit_npc.water,distance=..64] unless block ~-3 ~-2 ~ minecraft:sea_lantern run return run tellraw @s {"text":"Bệ đáp bị chắn hoặc hỏng. Bạn vẫn ở vị trí an toàn.","color":"yellow"}
execute at @n[type=minecraft:interaction,tag=tm.spirit_npc.water,distance=..64] unless block ~-3 ~-1 ~ minecraft:air run return run tellraw @s {"text":"Bệ đáp bị chắn hoặc hỏng. Bạn vẫn ở vị trí an toàn.","color":"yellow"}
execute at @n[type=minecraft:interaction,tag=tm.spirit_npc.water,distance=..64] unless block ~-3 ~0 ~ minecraft:air run return run tellraw @s {"text":"Bệ đáp bị chắn hoặc hỏng. Bạn vẫn ở vị trí an toàn.","color":"yellow"}
execute if score @s tm.sr_trial_id matches 2 run function trip_monogatari:spirit_realm/trials/cleanup_player
execute at @n[type=minecraft:interaction,tag=tm.spirit_npc.water,distance=..64] run tp @s ~-3 ~-1 ~ facing ~ ~1 ~
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.7 1.25
