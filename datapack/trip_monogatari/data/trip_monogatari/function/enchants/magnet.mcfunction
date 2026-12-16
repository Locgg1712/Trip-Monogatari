# Pulls nearby dropped items & XP orbs within 7 blocks (paused while sneaking)
execute if entity @s[gamemode=spectator] run return 0
tp @e[type=minecraft:item,distance=0.8..7,tag=!tm.no_magnet,tag=!tm.altar_item] ~ ~0.3 ~
tp @e[type=minecraft:experience_orb,distance=0.8..7] ~ ~0.3 ~
