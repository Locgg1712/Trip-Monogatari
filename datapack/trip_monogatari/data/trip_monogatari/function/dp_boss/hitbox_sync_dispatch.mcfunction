# Sync interaction hitboxes: centered body hitbox for all bosses + offset head/tail for multi-part bosses
execute as @e[type=minecraft:interaction,tag=tm.hitbox_body,distance=..24] if score @s tm.boss_uid = #c_uid tm.boss_uid run tp @s ~ ~ ~
execute if entity @s[tag=tm.bid.blighted_marrow] run function trip_monogatari:dp_boss/hitbox_sync/blighted_marrow
execute if entity @s[tag=tm.bid.hullbreaker] run function trip_monogatari:dp_boss/hitbox_sync/hullbreaker
execute if entity @s[tag=tm.bid.luxtructosaurus] run function trip_monogatari:dp_boss/hitbox_sync/luxtructosaurus
execute if entity @s[tag=tm.bid.tremorzilla] run function trip_monogatari:dp_boss/hitbox_sync/tremorzilla
execute if entity @s[tag=tm.bid.void_worm] run function trip_monogatari:dp_boss/hitbox_sync/void_worm
execute if entity @s[tag=tm.bid.warped_mosco] run function trip_monogatari:dp_boss/hitbox_sync/warped_mosco
