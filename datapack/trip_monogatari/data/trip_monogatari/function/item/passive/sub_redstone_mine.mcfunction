scoreboard players set @p[distance=..7] tm.combo 0
execute store result score @p[distance=..7] tm.wp_cd run time query gametime
summon minecraft:marker ~ ~0.1 ~ {Tags:["tm.marker","tm.wp_telegraph","tm.wp_mine","smithed.entity"]}
scoreboard players set @n[type=minecraft:marker,tag=tm.wp_mine,distance=..1] tm.vfx_ttl 20
playsound minecraft:block.lever.click player @a[distance=..20] ~ ~ ~ 1.1 1.4
