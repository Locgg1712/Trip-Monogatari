# Boss Core died or disappeared -> remove BossBar, purge parts, fire drops (unless despawning)
execute store result storage trip_monogatari:dp_boss uid int 1 run scoreboard players get @s tm.boss_uid
function trip_monogatari:dp_boss/bar_remove with storage trip_monogatari:dp_boss
scoreboard players operation #d_uid tm.boss_uid = @s tm.boss_uid
execute as @e[type=minecraft:item_display,tag=tm.dp_part,distance=..36] if score @s tm.boss_uid = #d_uid tm.boss_uid run kill @s
execute as @e[type=minecraft:interaction,tag=tm.dp_hitbox,distance=..36] if score @s tm.boss_uid = #d_uid tm.boss_uid run kill @s
execute if entity @s[tag=!tm.dp_despawning] run function trip_monogatari:dp_boss/death_dispatch
kill @s
