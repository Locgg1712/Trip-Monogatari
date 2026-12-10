tag @s add tm.lava_bite_ready
scoreboard players set @s tm.lava_window 50
# Explosive molten splash right at bobber!
particle minecraft:lava ~ ~0.28 ~ 0.35 0.28 0.35 0.12 22 force @a[distance=..48]
particle minecraft:flame ~ ~0.28 ~ 0.42 0.32 0.42 0.1 28 force @a[distance=..48]
particle minecraft:dust{color:[1.0,0.84,0.12],scale:1.65} ~ ~0.35 ~ 0.35 0.22 0.35 0.05 18 force @a[distance=..48]
playsound minecraft:entity.fishing_bobber.splash block @a[distance=..28] ~ ~ ~ 1.5 0.78
playsound minecraft:block.lava.pop block @a[distance=..28] ~ ~ ~ 1.4 1.35
playsound minecraft:entity.blaze.shoot block @a[distance=..28] ~ ~ ~ 0.65 1.55
# Actionbar urgent alert to angler!
title @p[distance=..32] actionbar [{"text":"✦ [CÁ DUNG NHAM CẮN CÂU!] ","color":"gold","bold":true},{"text":"Giật cần (Chuột Phải) ngay!","color":"yellow"}]
