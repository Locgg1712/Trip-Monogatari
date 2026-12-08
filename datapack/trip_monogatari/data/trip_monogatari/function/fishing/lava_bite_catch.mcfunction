scoreboard players set @s tm.lava_bite 0
particle minecraft:flame ~ ~0.4 ~ 0.35 0.35 0.35 0.08 18 force
playsound minecraft:block.lava.pop block @a[distance=..16] ~ ~ ~ 1.2 1.1
playsound minecraft:entity.player.levelup master @p[distance=..28] ~ ~ ~ 0.5 1.5
loot give @p[distance=..28] loot trip_monogatari:fishing/nether_lava
tellraw @p[distance=..28] [{"text":"✦ [Câu Dung Nham] ","color":"gold","bold":true},{"text":"Kéo lên thành công một loài Cá Địa Ngục quý hiếm!","color":"yellow"}]
