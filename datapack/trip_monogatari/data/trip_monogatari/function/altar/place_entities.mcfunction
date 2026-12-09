# Summon Forge Altar anchor marker + rotating 3D glowing emblem above block center (~ ~1.0 ~)
summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.forge_altar","smithed.entity"]}
summon minecraft:item_display ~ ~0.45 ~ {Tags:["tm.forge_altar_disp","smithed.entity"],item:{id:"minecraft:nether_star",count:1},billboard:"fixed",Glowing:1b,brightness:{block:15,sky:15},transformation:{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],translation:[0.0f,0.0f,0.0f],scale:[0.55f,0.55f,0.55f]}}
particle minecraft:totem_of_undying ~ ~0.5 ~ 0.6 0.6 0.6 0.12 35 force
particle minecraft:end_rod ~ ~0.4 ~ 0.5 0.5 0.5 0.08 24 force
playsound minecraft:block.beacon.activate player @a[distance=..28] ~ ~ ~ 1.1 1.2
playsound minecraft:block.enchantment_table.use player @a[distance=..28] ~ ~ ~ 1.0 0.9
