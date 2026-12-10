playsound minecraft:block.bell.use player @a[distance=..28] ~ ~ ~ 1.4 0.72
execute positioned ^ ^0.15 ^4.5 run summon minecraft:marker ~ ~ ~ {Tags:["tm.marker","tm.wp_telegraph","tm.wp_plague","smithed.entity"]}
execute positioned ^ ^0.15 ^4.5 run scoreboard players set @n[type=minecraft:marker,tag=tm.wp_plague,distance=..1] tm.vfx_ttl 40
