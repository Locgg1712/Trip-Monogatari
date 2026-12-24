# Clean stale portal animation / orbit entities around this 3x3 portal center
$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run kill @e[type=minecraft:marker,tag=tm.portal_cinematic,distance=..9]
$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run kill @e[type=minecraft:marker,tag=tm.portal_orbit_hub,distance=..9]
$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run kill @e[type=minecraft:item_display,tag=tm.orbit_eye,distance=..9]
# Spawn pure-datapack cinematic hub marker at portal center
$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run summon minecraft:marker ~ ~ ~ {Tags:["tm.portal_cinematic","tm.marker","smithed.entity","smithed.strict"]}
# Launch the 12 EXACT chosen 3D Eye Orbs from the portal frame ring
$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run function trip_monogatari:end_remastered/portal/spawn_orbs_macro with storage trip_monogatari:portal
