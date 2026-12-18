# Direct seeker from Zephyra to Gale Sentinel at The Unbound Aerie
execute unless score @s tm.elem_air_state matches 3.. run scoreboard players set @s tm.elem_air_state 3
execute unless entity @e[type=minecraft:interaction,tag=tm.sentinel_npc.air,distance=..48] positioned ~16 ~ ~ run function trip_monogatari:spirit_realm/entities/gale_sentinel/spawn
execute as @n[type=minecraft:interaction,tag=tm.sentinel_npc.air,distance=..48] at @s run tp @p[distance=..52] ~-3 ~ ~ facing entity @s eyes
playsound minecraft:entity.enderman.teleport player @s ~ ~ ~ 0.5 1.3
tellraw @s [{"text":"[Zephyra] ","color":"#C8FFF2","bold":true},{"text":"Hãy trò chuyện với Gale Sentinel để bắt đầu The Trial of Freedom (Thử Thách Tự Do).","color":"white"}]
dialog show @s trip_monogatari:sentinel_air_hub
