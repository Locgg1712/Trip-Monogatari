# Dialog, survival, Curios, Race/Element & Boss Companion trigger handlers
execute as @a[scores={tm_dialog=1..}] run function trip_monogatari:dialog/handle_trigger
execute as @a[scores={tm_waystone=1..}] at @s run function trip_monogatari:survival/waystones/handle_trigger
execute as @a[scores={tm_curios=1..}] at @s run function trip_monogatari:curios/handle_trigger
execute as @a[scores={tm_char=1..}] at @s run function trip_monogatari:character/handle_trigger
execute as @a[scores={tm_skill=1..}] at @s run function trip_monogatari:character/handle_skill_trigger
execute as @a[scores={tm_rank=1..}] at @s run function trip_monogatari:boss_system/altar_rank/handle_trigger
execute as @a[scores={tm_dummy=1..}] at @s run function trip_monogatari:boss_system/dummy/handle_trigger
