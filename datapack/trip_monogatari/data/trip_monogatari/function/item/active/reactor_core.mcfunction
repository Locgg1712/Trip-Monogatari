playsound minecraft:entity.warden.sonic_charge player @a[distance=..28] ~ ~ ~ 1.3 0.85
effect give @s minecraft:wither 2 0 true
effect give @s minecraft:slowness 2 0 true
summon minecraft:marker ~ ~0.15 ~ {Tags:["tm.marker","tm.wp_telegraph","tm.wp_reactor","smithed.entity"]}
scoreboard players set @n[type=minecraft:marker,tag=tm.wp_reactor,distance=..1] tm.vfx_ttl 20
