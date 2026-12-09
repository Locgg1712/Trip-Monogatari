# Claim this structure permanently so it spawns its Guardian Boss ONCE (no spam!)
summon minecraft:marker ~ ~ ~ {Tags:["tm.guard_claimed_grimgar_bugbear","smithed.entity"]}
scoreboard players set #g_spawned tm.misc 0
execute positioned ^ ^0.5 ^7 if block ~ ~ ~ #minecraft:replaceable if block ~ ~1 ~ #minecraft:replaceable run function trip_monogatari:structure_boss/exec_grimgar_bugbear
execute if score #g_spawned tm.misc matches 0 positioned ~ ~0.5 ~ run function trip_monogatari:structure_boss/exec_grimgar_bugbear
