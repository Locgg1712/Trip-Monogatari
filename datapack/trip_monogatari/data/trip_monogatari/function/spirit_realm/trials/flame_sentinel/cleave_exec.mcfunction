# Attack 01: Flame Cleave — Phase C Execution & Follow-Through
execute as @e[type=minecraft:marker,tag=tm.fs_cleave] at @s if entity @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..8] run function trip_monogatari:spirit_realm/trials/flame_sentinel/cleave_hit
kill @e[type=minecraft:marker,tag=tm.fs_cleave]
