# Multi-part interaction hitbox sync for warped_mosco
execute rotated ~ 0 positioned ^ ^0.80 ^2.40 as @e[type=minecraft:interaction,tag=tm.hitbox_head,distance=..28] if score @s tm.boss_uid = #c_uid tm.boss_uid run tp @s ~ ~ ~
