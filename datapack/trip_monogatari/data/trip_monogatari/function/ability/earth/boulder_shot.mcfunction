scoreboard players set #req_el tm.b_ok 4
function trip_monogatari:ability/validation/has_element
execute if score #ok tm.b_ok matches 0 run return 0
scoreboard players set #req_slot tm.b_ok 3
function trip_monogatari:ability/validation/cooldown_ready
execute if score #cd_ok tm.b_ok matches 0 run return 0
function trip_monogatari:ability/validation/valid_ground
execute if score #ground_ok tm.b_ok matches 0 run return 0

scoreboard players set @s tm.cd_b3 200
playsound minecraft:block.stone.break player @a[distance=..20] ~ ~ ~ 1 0.7
# Virtual boulder projectile (ZERO world block digging!)
execute anchored eyes positioned ^ ^ ^1.2 run summon minecraft:marker ~ ~ ~ {Tags:["tm.bending_proj","tm.proj_earth","smithed.entity"]}
execute as @n[type=minecraft:marker,tag=tm.proj_earth] run tp @s ~ ~ ~ ~ ~
execute as @n[type=minecraft:marker,tag=tm.proj_earth] run scoreboard players set @s tm.proj_ttl 18
execute as @n[type=minecraft:marker,tag=tm.proj_earth] run scoreboard players operation @s tm.pid = @p[distance=..3] tm.pid
