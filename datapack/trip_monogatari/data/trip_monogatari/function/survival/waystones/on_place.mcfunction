advancement revoke @s only trip_monogatari:event/waystone_place
execute unless score #waystones tm.cfg matches 1 run return 0
execute at @s run function trip_monogatari:survival/waystones/find_target_lodestone
execute unless score #ws_found tm.misc matches 1 run return 0
execute at @n[type=minecraft:marker,tag=tm.waystone_node,distance=..6] run particle minecraft:enchant ~ ~0.9 ~ 0.35 0.35 0.35 0.05 12
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.5 1.25
scoreboard players set @s tm.hud_alert_cd 3
title @s actionbar [{"text":"✦ Đã đặt Waystone! Chuột phải vào Lodestone để kích hoạt & dịch chuyển.","color":"aqua"}]
