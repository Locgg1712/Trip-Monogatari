# Flame Sentinel (Fire Trial Stage 3): upgraded 5-attack tactical combat AI!
execute as @e[type=minecraft:item_display,tag=tm.guardian_fire,distance=..22] at @s run function trip_monogatari:spirit_realm/trials/flame_sentinel/dispatch
# Water / Air / Earth Trial Guardians preserve their readable elemental pulse
execute at @e[type=minecraft:item_display,tag=tm.spirit_guardian,tag=!tm.guardian_fire,distance=..18] run playsound minecraft:block.bell.use player @a[distance=..16] ~ ~ ~ 0.8 0.7
execute at @e[type=minecraft:item_display,tag=tm.guardian_water,distance=..18] run particle minecraft:splash ~ ~0.8 ~ 2.5 0.5 2.5 0.08 24
execute at @e[type=minecraft:item_display,tag=tm.guardian_air,distance=..18] run particle minecraft:cloud ~ ~0.8 ~ 2.5 0.6 2.5 0.08 20
execute at @e[type=minecraft:item_display,tag=tm.guardian_earth,distance=..18] run particle minecraft:block{block_state:"minecraft:stone"} ~ ~0.6 ~ 2.5 0.3 2.5 0.08 24
execute at @e[type=minecraft:item_display,tag=tm.spirit_guardian,tag=!tm.guardian_fire,distance=..18] as @a[distance=..3.2,gamemode=!creative,gamemode=!spectator] run damage @s 3 minecraft:magic
