# Poof the 12 socketed frame blocks as they ascend into Stellarity's 12 orbiting 3D Eye Orbs!
execute as @e[type=minecraft:item_display,tag=tm.socketed_eye,distance=..8] at @s run particle minecraft:poof ~ ~0.4 ~ 0.1 0.1 0.1 0.05 10 force
kill @e[type=minecraft:item_display,tag=tm.socketed_eye,distance=..8]

# Apply the EXACT 12 chosen 3D Colored Eye Orbs onto Stellarity's 12 orbiting eyes (eye_1..eye_12)
function trip_monogatari:end_remastered/portal/swap_orbiting_macro with storage trip_monogatari:portal

# Standalone fallback if Stellarity is not installed
execute unless entity @e[type=minecraft:marker,tag=stellarity.end_portal,distance=..8] run fill ~-1 ~ ~-1 ~1 ~ ~1 minecraft:end_portal replace minecraft:air
execute unless entity @e[type=minecraft:marker,tag=stellarity.end_portal,distance=..8] run playsound minecraft:block.end_portal.spawn master @a ~ ~ ~ 1.5 1.0
