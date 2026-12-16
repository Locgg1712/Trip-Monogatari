# Multi-part interaction hitbox sync for tremorzilla
execute rotated ~ 0 positioned ^ ^5.20 ^3.60 as @e[type=minecraft:interaction,tag=tm.hitbox_head,distance=..28] if score @s tm.boss_uid = #c_uid tm.boss_uid run tp @s ~ ~ ~
execute rotated ~ 0 positioned ^ ^1.00 ^-5.40 as @e[type=minecraft:interaction,tag=tm.hitbox_tail,distance=..28] if score @s tm.boss_uid = #c_uid tm.boss_uid run tp @s ~ ~ ~
