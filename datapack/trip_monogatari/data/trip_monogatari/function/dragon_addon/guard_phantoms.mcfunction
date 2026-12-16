# Move 5: Crystal Guard Phantoms (13s CD; falls back to Chainfire if no crystals remain)
scoreboard players set #drg_cd tm.drg_cd 13
execute unless entity @e[type=minecraft:end_crystal,distance=..120] run function trip_monogatari:dragon_addon/ultra_fireball
execute unless entity @e[type=minecraft:end_crystal,distance=..120] run return 0
scoreboard players set #drg_ph tm.drg_step 0
execute as @e[type=minecraft:phantom,tag=tm.dragon_phantom,distance=..160] run scoreboard players add #drg_ph tm.drg_step 1
execute if score #drg_ph tm.drg_step matches 4.. run function trip_monogatari:dragon_addon/shockwave
execute if score #drg_ph tm.drg_step matches 4.. run return 0
title @a[distance=..96] actionbar {"text":"✦ Bóng Ma Hộ Vệ Pha Lê xuất hiện bảo vệ Trụ End!","color":"#818CF8","bold":true}
playsound minecraft:entity.phantom.swoop hostile @a[distance=..96] ~ ~ ~ 2.2 0.8
execute at @n[type=minecraft:end_crystal] run function trip_monogatari:dragon_addon/spawn_guard_pair
