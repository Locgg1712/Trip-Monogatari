scoreboard players remove @s tm.vfx_ttl 1

# Shogun 6x 3D Flying Katanas: hover & aim outward during exact 28t (1.4s) telegraph (ttl 21..48), then launch straight along the 6 exact damage lanes (ttl 1..20)!
execute if entity @s[tag=tm.vfx_shogun] if score @s tm.vfx_ttl matches 35..48 as @e[type=minecraft:item_display,tag=tm.vfx_shogun_blade,distance=..18] at @s run tp @s ~ ~0.03 ~
execute if entity @s[tag=tm.vfx_shogun] if score @s tm.vfx_ttl matches 21..34 as @e[type=minecraft:item_display,tag=tm.vfx_shogun_blade,distance=..18] at @s run tp @s ~ ~-0.03 ~
execute if entity @s[tag=tm.vfx_shogun] if score @s tm.vfx_ttl matches 1..20 as @e[type=minecraft:item_display,tag=tm.vfx_shogun_blade,distance=..22] at @s run function trip_monogatari:boss_vfx/move_shogun_blade

# Blazing Devil 3D Hellfire Trident: fly forward smoothly for 14 ticks
execute if entity @s[tag=tm.vfx_trident] if score @s tm.vfx_ttl matches 4..18 as @e[type=minecraft:item_display,tag=tm.vfx_trident_part,distance=..20] at @s run function trip_monogatari:boss_vfx/move_trident

# Witch 3D Splash Potion: descend smoothly onto locked ground target
execute if entity @s[tag=tm.vfx_potion] if score @s tm.vfx_ttl matches 1..14 as @e[type=minecraft:item_display,tag=tm.vfx_potion_part,distance=..14] at @s run tp @s ~ ~-0.38 ~ ~18 0

# Morbex Giant 3D Sweeping Scythe: swing smoothly across front 140-degree arc
execute if entity @s[tag=tm.vfx_scythe] if score @s tm.vfx_ttl matches 1..16 as @e[type=minecraft:item_display,tag=tm.vfx_scythe_part,distance=..14] at @s run tp @s ~ ~ ~ ~14 0

# Luxtructosaurus 3D Magma Meteor: plummet smoothly onto locked ground marker
execute if entity @s[tag=tm.vfx_meteor] if score @s tm.vfx_ttl matches 1..16 as @e[type=minecraft:block_display,tag=tm.vfx_meteor_part,distance=..22] at @s run function trip_monogatari:boss_vfx/move_meteor

# Magnetron 6x 3D Iron Shards / Void Worm Rift Shards: pull smoothly inward toward center
execute if entity @s[tag=tm.vfx_pull] if score @s tm.vfx_ttl matches 1..16 as @e[type=minecraft:block_display,tag=tm.vfx_pull_part,distance=..18] at @s facing entity @n[type=minecraft:marker,tag=tm.vfx_pull] feet run tp @s ^ ^ ^0.42

# V3 Zero-Shader VFX Models (telegraph_ring, heaven_beam_charge, discharge_pulse): slow cinematic spin
execute if entity @s[tag=tm.vfx_telegraph] as @e[type=minecraft:item_display,tag=tm.vfx_telegraph_part,distance=..32] at @s run tp @s ~ ~ ~ ~6 0
execute if entity @s[tag=tm.vfx_beam] as @e[type=minecraft:item_display,tag=tm.vfx_beam_part,distance=..32] at @s run tp @s ~ ~ ~ ~12 0
execute if entity @s[tag=tm.vfx_discharge] as @e[type=minecraft:item_display,tag=tm.vfx_discharge_part,distance=..32] at @s run tp @s ~ ~ ~ ~-10 0

# Orphan Boss Watchdog: auto-purge immediately if caster Boss died/despawned/unloaded
execute unless entity @e[tag=trip_boss,distance=..40] run scoreboard players set @s tm.vfx_ttl 0
# Guaranteed Auto-Cleanup at ttl <= 0 (0 leaked entities EVER!)
execute if score @s tm.vfx_ttl matches ..0 run function trip_monogatari:boss_vfx/cleanup
