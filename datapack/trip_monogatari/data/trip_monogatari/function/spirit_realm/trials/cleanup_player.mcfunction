# Multiplayer-isolated cleanup: ONLY removes trial markers/displays belonging to THIS player's tm.pid!
scoreboard players operation #cl_pid tm.pid = @s tm.pid
execute as @e[type=minecraft:interaction,tag=tm.trial_ent,distance=..64] if score @s tm.pid = #cl_pid tm.pid run kill @s
execute as @e[type=minecraft:text_display,tag=tm.trial_ent,distance=..64] if score @s tm.pid = #cl_pid tm.pid run kill @s
execute as @e[type=minecraft:item_display,tag=tm.trial_ent,distance=..64] if score @s tm.pid = #cl_pid tm.pid run kill @s
execute as @e[type=minecraft:block_display,tag=tm.trial_ent,distance=..64] if score @s tm.pid = #cl_pid tm.pid run kill @s
execute as @e[type=minecraft:marker,tag=tm.trial_ent,distance=..64] if score @s tm.pid = #cl_pid tm.pid run kill @s
