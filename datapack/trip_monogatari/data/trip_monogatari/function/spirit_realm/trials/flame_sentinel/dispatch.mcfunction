# Flame Sentinel — 5-Attack Tactical Combat Dispatcher (MC 26.3 Zero-Shader)
# Called at @e[type=minecraft:item_display,tag=tm.guardian_fire] every 4s during Fire Trial Stage 3
execute if entity @p[distance=..22] run tp @s ~ ~ ~ facing entity @p[distance=..22] feet
# Reset transformation smoothly to neutral hover
data merge entity @s {interpolation_duration:6,start_interpolation:0,transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[1.6f,1.6f,1.6f]}}

scoreboard players add #cycle tm.fs_cycle 1
execute if score #cycle tm.fs_cycle matches 6.. run scoreboard players set #cycle tm.fs_cycle 1

# Cycle 1: Close-range Flame Cleave (<6.5b) or Blazing Spear if target keeps distance
execute if score #cycle tm.fs_cycle matches 1 if entity @p[distance=..6.5] run function trip_monogatari:spirit_realm/trials/flame_sentinel/cleave_prep
execute if score #cycle tm.fs_cycle matches 1 unless entity @p[distance=..6.5] run function trip_monogatari:spirit_realm/trials/flame_sentinel/spear_prep

# Cycle 2: Blazing Spear (ranged fire projectile)
execute if score #cycle tm.fs_cycle matches 2 run function trip_monogatari:spirit_realm/trials/flame_sentinel/spear_prep

# Cycle 3: Inferno Slam (heavy dual-arm ground shockwave)
execute if score #cycle tm.fs_cycle matches 3 run function trip_monogatari:spirit_realm/trials/flame_sentinel/slam_prep

# Cycle 4: Ring of Cinders (4 flame nodes -> 3-stage expanding annular ring)
execute if score #cycle tm.fs_cycle matches 4 run function trip_monogatari:spirit_realm/trials/flame_sentinel/ring_prep

# Cycle 5: Eternal Inferno Ultimate (core overload + 4 telegraphed arena meteors)
execute if score #cycle tm.fs_cycle matches 5 run function trip_monogatari:spirit_realm/trials/flame_sentinel/inferno_prep
