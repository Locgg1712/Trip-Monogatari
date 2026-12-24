# Strip any naturally pre-generated vanilla eye=true frames so all 12 custom Eyes are required
fill ~-5 ~-2 ~-5 ~5 ~2 ~5 minecraft:end_portal_frame[eye=false,facing=north] replace minecraft:end_portal_frame[eye=true,facing=north]
fill ~-5 ~-2 ~-5 ~5 ~2 ~5 minecraft:end_portal_frame[eye=false,facing=south] replace minecraft:end_portal_frame[eye=true,facing=south]
fill ~-5 ~-2 ~-5 ~5 ~2 ~5 minecraft:end_portal_frame[eye=false,facing=east] replace minecraft:end_portal_frame[eye=true,facing=east]
fill ~-5 ~-2 ~-5 ~5 ~2 ~5 minecraft:end_portal_frame[eye=false,facing=west] replace minecraft:end_portal_frame[eye=true,facing=west]

# Do not attach new slots if this portal is already open or running Stellarity animation
execute if entity @e[type=minecraft:marker,tag=stellarity.end_portal,distance=..10] run return 0
execute if entity @e[type=minecraft:marker,tag=stellarity.end_portal_animation,distance=..10] run return 0
execute if entity @e[type=minecraft:marker,tag=tm.portal_orbit_hub,distance=..10] run return 0
execute if entity @e[type=minecraft:marker,tag=tm.portal_cinematic,distance=..10] run return 0

execute align xyz positioned ~0.5 ~0 ~0.5 run function trip_monogatari:end_remastered/portal/scan_y_layer
execute align xyz positioned ~0.5 ~-1 ~0.5 run function trip_monogatari:end_remastered/portal/scan_y_layer
execute align xyz positioned ~0.5 ~1 ~0.5 run function trip_monogatari:end_remastered/portal/scan_y_layer
