# Decrement custom enchantment cooldowns once per second
execute as @a[scores={tm.ench_vamp_cd=1..}] run scoreboard players remove @s tm.ench_vamp_cd 1
execute as @a[scores={tm.ench_exec_cd=1..}] run scoreboard players remove @s tm.ench_exec_cd 1
execute as @a[scores={tm.ench_soul_cd=1..}] run scoreboard players remove @s tm.ench_soul_cd 1
execute as @a[scores={tm.ench_storm_cd=1..}] run scoreboard players remove @s tm.ench_storm_cd 1
execute as @a[scores={tm.ench_echo_cd=1..}] run scoreboard players remove @s tm.ench_echo_cd 1
execute as @a[scores={tm.ench_lava_cd=1..}] run scoreboard players remove @s tm.ench_lava_cd 1
execute as @a[scores={tm.ench_prop_cd=1..}] run scoreboard players remove @s tm.ench_prop_cd 1
# Clear stale crop-mined counters when not holding a hoe
execute as @a[scores={tm.ench_crop_w=1..}] unless items entity @s weapon.mainhand #minecraft:hoes run scoreboard players set @s tm.ench_crop_w 0
execute as @a[scores={tm.ench_crop_c=1..}] unless items entity @s weapon.mainhand #minecraft:hoes run scoreboard players set @s tm.ench_crop_c 0
execute as @a[scores={tm.ench_crop_p=1..}] unless items entity @s weapon.mainhand #minecraft:hoes run scoreboard players set @s tm.ench_crop_p 0
execute as @a[scores={tm.ench_crop_b=1..}] unless items entity @s weapon.mainhand #minecraft:hoes run scoreboard players set @s tm.ench_crop_b 0
execute as @a[scores={tm.ench_crop_n=1..}] unless items entity @s weapon.mainhand #minecraft:hoes run scoreboard players set @s tm.ench_crop_n 0
