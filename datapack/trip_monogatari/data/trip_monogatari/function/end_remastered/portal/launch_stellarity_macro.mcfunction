# Spawn Stellarity's exact native End Portal opening animation marker at the 3x3 center!
$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run summon minecraft:marker ~ ~ ~ {Tags:["stellarity.end_portal_animation","stellarity.marker","smithed.entity","smithed.strict"]}
# Spawn our synced bridge marker to lift our 12 3D Colored Eyes into Stellarity's 12 orbiting slots at tick 131 (with standalone fallback)
$execute positioned $(cx) $(cy) $(cz) align xyz positioned ~0.5 ~ ~0.5 run summon minecraft:marker ~ ~ ~ {Tags:["tm.portal_cinematic","tm.marker","smithed.entity","smithed.strict"]}
