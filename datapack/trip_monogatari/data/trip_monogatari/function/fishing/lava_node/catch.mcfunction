tag @s remove tm.lava_bite_ready
# Fiery celebration fountain
particle minecraft:flame ~ ~0.45 ~ 0.35 0.45 0.35 0.12 36 force @a[distance=..56]
particle minecraft:lava ~ ~0.4 ~ 0.35 0.35 0.35 0.14 24 force @a[distance=..56]
particle minecraft:dust{color:[1.0,0.78,0.12],scale:1.7} ~ ~0.55 ~ 0.45 0.45 0.45 0.06 24 force @a[distance=..56]
particle minecraft:campfire_cosy_smoke ~ ~0.6 ~ 0.25 0.35 0.25 0.04 10 force @a[distance=..56]
# 360-degree expanding molten ripple wave (Stellarity Void Fishing style!)
scoreboard players set #lwave tm.misc 0
function trip_monogatari:fishing/lava_node/wave
# Triumphant sounds
playsound minecraft:block.lava.pop block @a[distance=..28] ~ ~ ~ 1.4 1.15
playsound minecraft:entity.player.levelup master @p[distance=..32] ~ ~ ~ 0.55 1.45
playsound minecraft:entity.experience_orb.pickup master @p[distance=..32] ~ ~ ~ 0.8 1.2
# Grant Nether Lava Fish safely directly to angler via Tide Fishing V2 (cm/rarity/PB + never burns in lava!)
execute as @p[distance=..32] at @s run function trip_monogatari:fishing_v2/on_lava_catch
xp add @p[distance=..32] 6 points
title @p[distance=..32] actionbar [{"text":"✦ [CÂU DUNG NHAM] ","color":"gold","bold":true},{"text":"Giật cần thành công! Cá Địa Ngục đã vào túi đồ!","color":"yellow"}]
tellraw @p[distance=..32] [{"text":"✦ [Câu Dung Nham] ","color":"gold","bold":true},{"text":"Kéo lên thành công một loài Cá Địa Ngục quý hiếm! (+6 XP)","color":"yellow"}]
kill @s
