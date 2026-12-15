execute store result score #now tm.misc run time query gametime
# Hell Boots in Nether -> Speed I
execute if predicate trip_monogatari:whq/boots_hell if predicate trip_monogatari:dim/is_nether run effect give @s minecraft:speed 2 0 true
# Quartz Boots out of combat >= 4s (80t) -> Speed I
scoreboard players operation #dt tm.misc = #now tm.misc
scoreboard players operation #dt tm.misc -= @s tm.last_hurt
execute if predicate trip_monogatari:whq/boots_quartz if score #dt tm.misc matches 80.. run effect give @s minecraft:speed 2 0 true
# Warden 4/4 Resonant Sense (13.5b hostile scan, 8s CD)
execute if predicate trip_monogatari:whq/full_warden if score #now tm.misc >= @s tm.rs_cd run function trip_monogatari:whq/combat/resonant_sense
# Quartz 4/4 Crystal Charge expiry (6s = 120t)
execute if score @s tm.cc_stacks matches 1.. if score #now tm.misc >= @s tm.cc_exp run scoreboard players set @s tm.cc_stacks 0
# Tool & Amethyst Geode mining hooks (zero loot table overwrite!)
execute if score @s tm.m_amethyst matches 1.. run function trip_monogatari:whq/combat/on_mine_amethyst
execute if score @s tm.m_sculk matches 1.. run function trip_monogatari:whq/combat/on_mine_sculk
execute if score @s tm.m_hell_ore matches 1.. run function trip_monogatari:whq/combat/on_mine_hell
execute if score @s tm.m_quartz_ore matches 1.. run function trip_monogatari:whq/combat/on_mine_quartz
execute as @e[type=#trip_monogatari:hostile_mobs,tag=tm.whq.soul_decay,distance=..24] at @s run function trip_monogatari:whq/combat/tick_soul_decay
