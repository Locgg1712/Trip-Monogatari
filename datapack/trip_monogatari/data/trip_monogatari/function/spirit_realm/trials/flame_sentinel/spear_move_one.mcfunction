# Attack 02: Single 2.0b projectile step + collision detection
tp @s ^ ^ ^2.0
scoreboard players remove @s tm.fs_step 1
# Golden core + orange outer flame spear silhouette
particle minecraft:end_rod ^ ^ ^ 0.08 0.08 0.08 0.01 4
particle minecraft:flame ^ ^ ^ 0.18 0.18 0.18 0.02 10
particle minecraft:small_flame ^ ^ ^-0.7 0.15 0.15 0.15 0.02 6
# Impact on player
execute if entity @a[distance=..1.25,gamemode=!creative,gamemode=!spectator] run playsound minecraft:entity.generic.explode player @a[distance=..20] ~ ~ ~ 0.65 1.35
execute if entity @a[distance=..1.25,gamemode=!creative,gamemode=!spectator] run particle minecraft:lava ~ ~ ~ 0.4 0.4 0.4 0.05 10
execute if entity @a[distance=..1.25,gamemode=!creative,gamemode=!spectator] as @a[distance=..1.25,gamemode=!creative,gamemode=!spectator] run damage @s 4.0 minecraft:on_fire
execute if entity @a[distance=..1.25,gamemode=!creative,gamemode=!spectator] run scoreboard players set @s tm.fs_step 0
# Stop on solid block collision
execute unless block ~ ~ ~ #minecraft:air run particle minecraft:lava ~ ~ ~ 0.3 0.3 0.3 0.05 6
execute unless block ~ ~ ~ #minecraft:air run scoreboard players set @s tm.fs_step 0
