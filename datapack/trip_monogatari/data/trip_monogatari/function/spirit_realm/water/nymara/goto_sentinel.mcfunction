# Direct seeker from Nymara to Tideborn Warden at The Drowned Confluence
execute unless score @s tm.elem_water_state matches 3.. run scoreboard players set @s tm.elem_water_state 3
execute unless entity @e[type=minecraft:interaction,tag=tm.sentinel_npc.water,distance=..48] positioned ~16 ~ ~ run function trip_monogatari:spirit_realm/entities/tideborn_warden/spawn
execute as @n[type=minecraft:interaction,tag=tm.sentinel_npc.water,distance=..48] at @s run tp @p[distance=..52] ~-3 ~ ~ facing entity @s eyes
playsound minecraft:entity.enderman.teleport player @s ~ ~ ~ 0.5 1.3
tellraw @s [{"text":"[Nymara] ","color":"#6EE7F8","bold":true},{"text":"Hãy trò chuyện với Tideborn Warden để bắt đầu The Trial of Adaptation (Thử Thách Thích Nghi).","color":"white"}]
dialog show @s trip_monogatari:sentinel_water_hub
