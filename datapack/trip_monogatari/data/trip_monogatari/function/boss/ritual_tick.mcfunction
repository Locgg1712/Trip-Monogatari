scoreboard players add @s tm.clock 1
execute if score @s tm.clock matches 1..59 run particle minecraft:enchant ~ ~1.2 ~ 1.2 0.8 1.2 0.15 12 force
execute if score @s tm.clock matches 20 run playsound minecraft:block.beacon.ambient block @a[distance=..48] ~ ~ ~ 1.2 0.7
execute if score @s tm.clock matches 40 run playsound minecraft:block.beacon.ambient block @a[distance=..48] ~ ~ ~ 1.4 1.1
execute if score @s tm.clock matches 60 if entity @s[tag=tm.summon_void_worm] run function trip_monogatari:boss/exec_spawn_void_worm
execute if score @s tm.clock matches 60 if entity @s[tag=tm.summon_warped_mosco] run function trip_monogatari:boss/exec_spawn_warped_mosco
execute if score @s tm.clock matches 60 if entity @s[tag=tm.summon_tremorzilla] run function trip_monogatari:boss/exec_spawn_tremorzilla
execute if score @s tm.clock matches 60 if entity @s[tag=tm.summon_hullbreaker] run function trip_monogatari:boss/exec_spawn_hullbreaker
execute if score @s tm.clock matches 60 if entity @s[tag=tm.summon_luxtructosaurus] run function trip_monogatari:boss/exec_spawn_luxtructosaurus
execute if score @s tm.clock matches 60 if entity @s[tag=tm.summon_witch_sister] run function trip_monogatari:boss/exec_spawn_witch_sister
execute if score @s tm.clock matches 65.. run kill @s
