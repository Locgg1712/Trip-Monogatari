advancement revoke @s only trip_monogatari:event/fishing_crate_abyssal
loot give @s loot trip_monogatari:fishing_v2/crate_abyssal_rewards
xp add @s 90 points
scoreboard players add @s tm.fish_crates 1
playsound minecraft:entity.player.levelup player @s ~ ~ ~ 0.85 1.4
particle minecraft:totem_of_undying ~ ~1.1 ~ 0.45 0.45 0.45 0.12 20 force @a[distance=..28]
tellraw @s [{"text":"🎁 [MỞ RƯƠNG] ","color":"gold","bold":true},{"text":"Đã mở Rương Vực Thẳm Huyền Thoại","color":"#C084FC","bold":true},{"text":" (+90 XP & chiến lợi phẩm vào túi đồ)!","color":"green"}]
