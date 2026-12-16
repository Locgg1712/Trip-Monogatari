# Multi-part interaction hitbox sync for void_worm
execute rotated ~ 0 positioned ^ ^0.40 ^5.40 as @e[type=minecraft:interaction,tag=tm.hitbox_head,distance=..28] if score @s tm.boss_uid = #c_uid tm.boss_uid run tp @s ~ ~ ~
execute rotated ~ 0 positioned ^ ^0.30 ^0.00 as @e[type=minecraft:interaction,tag=tm.hitbox_body,distance=..28] if score @s tm.boss_uid = #c_uid tm.boss_uid run tp @s ~ ~ ~
execute rotated ~ 0 positioned ^ ^0.30 ^-5.60 as @e[type=minecraft:interaction,tag=tm.hitbox_tail,distance=..28] if score @s tm.boss_uid = #c_uid tm.boss_uid run tp @s ~ ~ ~
