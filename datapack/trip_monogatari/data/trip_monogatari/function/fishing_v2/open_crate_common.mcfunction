advancement revoke @s only trip_monogatari:event/fishing_crate_common
loot give @s loot trip_monogatari:fishing_v2/crate_common_rewards
xp add @s 20 points
scoreboard players add @s tm.fish_crates 1
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.85 1.1
particle minecraft:happy_villager ~ ~1.1 ~ 0.45 0.45 0.45 0.12 20 force @a[distance=..28]
tellraw @s [{"text":"🎁 [MỞ RƯƠNG] ","color":"gold","bold":true},{"text":"Đã mở Rương Kho Báu Thường","color":"#E5E7EB","bold":true},{"text":" (+20 XP & chiến lợi phẩm vào túi đồ)!","color":"green"}]
