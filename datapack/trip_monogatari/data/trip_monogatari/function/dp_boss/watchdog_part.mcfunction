# Kill any orphan rig display or interaction hitbox whose Boss Core is missing/dead
scoreboard players operation #w_uid tm.boss_uid = @s tm.boss_uid
scoreboard players set #w_alive tm.misc 0
execute as @e[type=#trip_monogatari:boss_entity_types,tag=tm.dp_boss_core,distance=..32] if score @s tm.boss_uid = #w_uid tm.boss_uid run scoreboard players set #w_alive tm.misc 1
execute if score #w_alive tm.misc matches 0 run kill @s
