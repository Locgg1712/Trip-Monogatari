advancement revoke @s only trip_monogatari:event/fishing_crate_rare
loot give @s loot trip_monogatari:fishing_v2/crate_rare_rewards
xp add @s 45 points
scoreboard players add @s tm.fish_crates 1
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.85 1.25
particle minecraft:enchant ~ ~1.1 ~ 0.45 0.45 0.45 0.12 20 force @a[distance=..28]
tellraw @s [{"text":"🎁 [MỞ RƯƠNG] ","color":"gold","bold":true},{"text":"Đã mở Rương Hải Lưu Hiếm","color":"#38BDF8","bold":true},{"text":" (+45 XP & chiến lợi phẩm vào túi đồ)!","color":"green"}]
