scoreboard players remove @s tm.b_wshield_t 1
execute if score #tick tm.clock matches 0 run particle minecraft:bubble_pop ~ ~1.1 ~ 0.9 0.6 0.9 0.03 14
execute if score #tick tm.clock matches 10 run particle minecraft:dust{color:[0.14,0.56,0.71],scale:1.1} ~ ~1.1 ~ 0.9 0.5 0.9 0 12
# Deflect incoming hostile projectiles within 2.5b
kill @e[type=minecraft:arrow,distance=..2.5,nbt={inGround:0b}]
kill @e[type=minecraft:small_fireball,distance=..2.8]
