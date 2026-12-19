execute store result score #now tm.misc run time query gametime
function trip_monogatari:whq/combat/sync_sets
function trip_monogatari:whq/combat/check_resets
# Seamless upgrade for legacy pre-V2 Quartz Bows missing technical mark enchantment
execute if predicate trip_monogatari:whq/quartz_bow_needs_mark run item modify entity @s weapon.mainhand trip_monogatari:whq/ensure_quartz_bow_mark
# Hell 2/4 Wither -10% duration
execute if score @s tm.whq_h matches 2.. run function trip_monogatari:whq/combat/hell_wither_reduce
# Hell Boots in Nether -> Speed I
execute if predicate trip_monogatari:whq/boots_hell if predicate trip_monogatari:dim/is_nether run effect give @s minecraft:speed 2 0 true
# Quartz Boots out of combat >= 4s (80t) -> Speed I
scoreboard players operation #dt tm.misc = #now tm.misc
scoreboard players operation #dt tm.misc -= @s tm.last_hurt
execute if predicate trip_monogatari:whq/boots_quartz if score #dt tm.misc matches 80.. run effect give @s minecraft:speed 2 0 true
# Warden 2/4 Echo Awareness (9b hostile scan, 12s shared CD; never players/PvP)
execute if score @s tm.whq_w matches 2..3 if score #now tm.misc >= @s tm.rs_cd run function trip_monogatari:whq/combat/echo_awareness
# Warden 4/4 Resonant Sense (13.5b hostile scan, 8s shared CD)
execute if score @s tm.whq_w matches 4 if score #now tm.misc >= @s tm.rs_cd run function trip_monogatari:whq/combat/resonant_sense
# Mining hooks (zero loot table overwrite!)
execute if score @s tm.m_sculk matches 1.. run function trip_monogatari:whq/combat/on_mine_sculk
execute if score @s tm.m_sculk_vein matches 1.. run function trip_monogatari:whq/combat/on_mine_sculk
execute if score @s tm.m_sculk_sensor matches 1.. run function trip_monogatari:whq/combat/on_mine_sculk
execute if score @s tm.m_sculk_csensor matches 1.. run function trip_monogatari:whq/combat/on_mine_sculk
execute if score @s tm.m_sculk_cat matches 1.. run function trip_monogatari:whq/combat/on_mine_sculk
execute if score @s tm.m_sculk_shr matches 1.. run function trip_monogatari:whq/combat/on_mine_sculk
execute if score @s tm.m_hell_ore matches 1.. run scoreboard players set @s tm.m_hell_ore 0
function trip_monogatari:whq/combat/on_mine_amethyst_all
