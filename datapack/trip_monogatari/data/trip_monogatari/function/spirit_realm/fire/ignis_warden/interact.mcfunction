# Interact with Ignis Warden (Fair guardian — NEVER grants Spirit Soul!)
execute as @e[type=minecraft:marker,tag=tm.se_id.ignis_warden,distance=..10] run scoreboard players set @s tm.se_pose 1
playsound minecraft:block.bell.resonate player @s ~ ~ ~ 0.65 0.95
execute if score @s tm.elem_fire_state matches 5.. run return run dialog show @s trip_monogatari:sentinel_fire_confirmed
dialog show @s trip_monogatari:sentinel_fire_hub
