scoreboard players remove @s tm.vfx_ttl 1

# 1. Redstone Mine (20t warning -> explode 3.5b at 0)
execute if entity @s[tag=tm.wp_mine] if score @s tm.vfx_ttl matches 1..20 run particle minecraft:dust{color:[1.0,0.2,0.15],scale:1.5} ~ ~0.2 ~ 1.2 0.1 1.2 0.01 5 force @a[distance=..32]
execute if entity @s[tag=tm.wp_mine] if score @s tm.vfx_ttl matches ..0 run function trip_monogatari:item/active/detonate_mine

# 2. Sunbreak Solar Crater (16t warning -> explode 4.0b at 0)
execute if entity @s[tag=tm.wp_sunbreak] if score @s tm.vfx_ttl matches 1..16 run particle minecraft:dust{color:[0.98,0.45,0.09],scale:1.6} ~ ~0.2 ~ 1.4 0.1 1.4 0.01 6 force @a[distance=..32]
execute if entity @s[tag=tm.wp_sunbreak] if score @s tm.vfx_ttl matches ..0 run function trip_monogatari:item/active/detonate_sunbreak

# 3. Blighted Plague Bell (20t warning -> 2 pulses at ttl=20 and ttl=0)
execute if entity @s[tag=tm.wp_plague] if score @s tm.vfx_ttl matches 21..40 run particle minecraft:dust{color:[0.52,0.8,0.09],scale:1.6} ~ ~0.2 ~ 1.6 0.1 1.6 0.01 7 force @a[distance=..32]
execute if entity @s[tag=tm.wp_plague] if score @s tm.vfx_ttl matches 20 run function trip_monogatari:item/active/pulse_plague
execute if entity @s[tag=tm.wp_plague] if score @s tm.vfx_ttl matches 1..19 run particle minecraft:sneeze ~ ~0.3 ~ 1.5 0.3 1.5 0.02 4 force @a[distance=..32]
execute if entity @s[tag=tm.wp_plague] if score @s tm.vfx_ttl matches ..0 run function trip_monogatari:item/active/end_plague

# 4. Tremorzilla Primal Reactor Core (20t warning -> explode 5.0b at 0)
execute if entity @s[tag=tm.wp_reactor] if score @s tm.vfx_ttl matches 1..20 run particle minecraft:dust{color:[0.13,0.77,0.37],scale:1.8} ~ ~0.2 ~ 1.8 0.1 1.8 0.01 8 force @a[distance=..36]
execute if entity @s[tag=tm.wp_reactor] if score @s tm.vfx_ttl matches ..0 run function trip_monogatari:item/active/detonate_reactor
