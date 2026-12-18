# Interact with Rootwarden (Fair guardian — NEVER grants Spirit Soul!)
execute as @e[type=minecraft:marker,tag=tm.se_id.rootwarden,distance=..10] run scoreboard players set @s tm.se_pose 1
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.65 0.95
execute if score @s tm.elem_earth_state matches 5.. run return run dialog show @s trip_monogatari:sentinel_earth_confirmed
dialog show @s trip_monogatari:sentinel_earth_hub
