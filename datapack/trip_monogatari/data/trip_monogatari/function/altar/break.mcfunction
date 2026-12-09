# Clean up Altar if the pedestal block underneath is broken
kill @e[type=item_display,tag=tm.forge_altar_disp,distance=..1.8]
loot spawn ~ ~0.2 ~ loot trip_monogatari:item/forge_altar_core
playsound minecraft:block.beacon.deactivate player @a[distance=..20] ~ ~ ~ 0.9 1.1
particle minecraft:smoke ~ ~0.3 ~ 0.4 0.3 0.4 0.05 16 force
kill @s
