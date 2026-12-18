# Direct seeker from Eternal Flame to Ignis Warden at The Crucible of Resolve
execute unless score @s tm.elem_fire_state matches 3.. run scoreboard players set @s tm.elem_fire_state 3
execute unless entity @e[type=minecraft:interaction,tag=tm.sentinel_npc.fire,distance=..48] positioned ~16 ~ ~ run function trip_monogatari:spirit_realm/entities/ignis_warden/spawn
execute as @n[type=minecraft:interaction,tag=tm.sentinel_npc.fire,distance=..48] at @s run tp @p[distance=..52] ~-3 ~ ~ facing entity @s eyes
playsound minecraft:entity.enderman.teleport player @s ~ ~ ~ 0.5 1.3
tellraw @s [{"text":"[Eternal Flame] ","color":"#FF9638","bold":true},{"text":"Hãy trò chuyện với Ignis Warden để bắt đầu The Trial of Resolve (Thử Thách Ý Chí).","color":"white"}]
dialog show @s trip_monogatari:sentinel_fire_hub
