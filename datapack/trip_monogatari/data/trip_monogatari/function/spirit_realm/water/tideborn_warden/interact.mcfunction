# Interact with Tideborn Warden (Fair guardian — NEVER grants Spirit Soul!)
execute as @e[type=minecraft:marker,tag=tm.se_id.tideborn_warden,distance=..10] run scoreboard players set @s tm.se_pose 1
playsound minecraft:block.amethyst_block.chime player @s ~ ~ ~ 0.65 0.95
execute if score @s tm.elem_water_state matches 5.. run return run dialog show @s trip_monogatari:sentinel_water_confirmed
dialog show @s trip_monogatari:sentinel_water_hub
