scoreboard players set @p[distance=..7] tm.combo 0
execute store result score @p[distance=..7] tm.wp_cd run time query gametime
summon minecraft:marker ~ ~0.1 ~ {Tags:["tm.marker","tm.wp_telegraph","tm.wp_sunbreak","smithed.entity"]}
scoreboard players set @n[type=minecraft:marker,tag=tm.wp_sunbreak,distance=..1] tm.vfx_ttl 16
playsound minecraft:item.firecharge.use player @a[distance=..22] ~ ~ ~ 1.0 0.8
effect give @p[distance=..7] minecraft:fire_resistance 5 0 true
