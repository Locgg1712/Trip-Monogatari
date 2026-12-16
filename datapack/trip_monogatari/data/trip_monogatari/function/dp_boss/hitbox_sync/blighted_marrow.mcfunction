# Multi-part interaction hitbox sync for blighted_marrow
execute rotated ~ 0 positioned ^ ^0.40 ^-2.50 as @e[type=minecraft:interaction,tag=tm.hitbox_tail,distance=..28] if score @s tm.boss_uid = #c_uid tm.boss_uid run tp @s ~ ~ ~
