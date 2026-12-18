# Attack 02: Blazing Spear — Independent Projectile Stepping (8 steps x 2.0b = 16b range)
execute as @e[type=minecraft:marker,tag=tm.fs_spear,scores={tm.fs_step=1..}] at @s run function trip_monogatari:spirit_realm/trials/flame_sentinel/spear_move_one
execute if entity @e[type=minecraft:marker,tag=tm.fs_spear,scores={tm.fs_step=1..}] run schedule function trip_monogatari:spirit_realm/trials/flame_sentinel/spear_step 2t replace
kill @e[type=minecraft:marker,tag=tm.fs_spear,scores={tm.fs_step=..0}]
