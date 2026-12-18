advancement revoke @s only trip_monogatari:event/spirit_interact_npc
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_gate_interact,distance=..5.5] run return run function trip_monogatari:spirit_realm/gate/on_interact_gate
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_return_interact,distance=..5.5] run return run function trip_monogatari:spirit_realm/gate/return_overworld
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_cartographer_interact,distance=..5.5] run return run function trip_monogatari:spirit_realm/cartographer/on_interact
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_pedestal,distance=..5.5] run return run function trip_monogatari:spirit_realm/ritual/on_interact_pedestal
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_trial_node,distance=..5.5] run return run function trip_monogatari:spirit_realm/trials/on_interact_node
execute if entity @e[type=minecraft:interaction,tag=tm.sentinel_npc,distance=..5.5] run return run function trip_monogatari:spirit_realm/spirits/on_interact_sentinel
execute if entity @e[type=minecraft:interaction,tag=tm.spirit_npc,distance=..5.5] run return run function trip_monogatari:spirit_realm/spirits/on_interact_spirit
