scoreboard players remove @s tm.proj_ttl 1
execute if score @s tm.proj_ttl matches ..0 run return run kill @s
# Advance 1.1b along facing vector; stop if hitting solid block
execute positioned ^ ^ ^1.1 unless block ~ ~ ~ #trip_monogatari:bending_replaceable run particle minecraft:smoke ~ ~ ~ 0.3 0.3 0.3 0.04 10
execute positioned ^ ^ ^1.1 unless block ~ ~ ~ #trip_monogatari:bending_replaceable run return run kill @s
tp @s ^ ^ ^1.1

# VFX trail (<= 8 particles/tick)
execute if entity @s[tag=tm.proj_fire] run particle minecraft:flame ~ ~ ~ 0.18 0.18 0.18 0.01 6
execute if entity @s[tag=tm.proj_earth] run particle minecraft:block{block_state:"minecraft:cobblestone"} ~ ~ ~ 0.25 0.25 0.25 0.04 8

# Exclude shooter cleanly by matching tm.pid so sprinting forward never self-hits!
scoreboard players operation #proj_pid tm.misc = @s tm.pid
execute as @a[distance=..4.0] if score @s tm.pid = #proj_pid tm.misc run tag @s add tm.proj_owner_tmp
scoreboard players set #hit tm.misc 0
execute if entity @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,distance=..1.8] run scoreboard players set #hit tm.misc 1
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_fire] as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,tag=!trip_boss,distance=..2.2] run damage @s 7 minecraft:on_fire
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_fire,tag=tm.proj_boosted] as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,tag=!trip_boss,distance=..2.2] run damage @s 2 minecraft:on_fire
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_fire] as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,tag=trip_boss,distance=..2.2] run damage @s 4 minecraft:on_fire
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_earth] as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,tag=!trip_boss,distance=..2.2] run damage @s 9 minecraft:mob_attack
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_earth] as @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,tag=trip_boss,distance=..2.2] run damage @s 5 minecraft:mob_attack
execute if score #hit tm.misc matches 1 if entity @s[tag=tm.proj_earth] run effect give @e[type=!#trip_monogatari:invalid_targets,tag=!tm.proj_owner_tmp,distance=..2.2] minecraft:slowness 2 1 false
tag @a[tag=tm.proj_owner_tmp] remove tm.proj_owner_tmp
execute if score #hit tm.misc matches 1 run playsound minecraft:entity.generic.explode player @a[distance=..18] ~ ~ ~ 0.5 1.4
execute if score #hit tm.misc matches 1 run kill @s
