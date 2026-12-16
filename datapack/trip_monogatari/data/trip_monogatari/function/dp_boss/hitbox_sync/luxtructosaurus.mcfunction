# Multi-part interaction hitbox sync for luxtructosaurus
execute rotated ~ 0 positioned ^ ^3.40 ^4.80 as @e[type=minecraft:interaction,tag=tm.hitbox_head,distance=..28] if score @s tm.boss_uid = #c_uid tm.boss_uid run tp @s ~ ~ ~
execute rotated ~ 0 positioned ^ ^0.80 ^-5.00 as @e[type=minecraft:interaction,tag=tm.hitbox_tail,distance=..28] if score @s tm.boss_uid = #c_uid tm.boss_uid run tp @s ~ ~ ~
