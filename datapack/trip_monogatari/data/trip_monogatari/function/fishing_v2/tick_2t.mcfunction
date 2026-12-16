# Self-throttled 2-tick cadence (non-blocking ActionBar Reel Tension Minigame)
execute unless score #fishing_v2 tm.cfg matches 1 run return 0
scoreboard players add #f2_t tm.clock 1
execute if score #f2_t tm.clock matches 1 run return 0
scoreboard players set #f2_t tm.clock 0
# Fast filter: only players holding a fishing rod outside The End (leaves Stellarity 100% untouched!)
execute as @a unless predicate trip_monogatari:dim/is_end if items entity @s weapon.* minecraft:fishing_rod at @s run function trip_monogatari:fishing_v2/player_bar_2t
# Decay grace timer for players who just reeled in or swapped away from rod
execute as @a[scores={tm.fish_grace=1..}] unless items entity @s weapon.* minecraft:fishing_rod run function trip_monogatari:fishing_v2/decay_grace
