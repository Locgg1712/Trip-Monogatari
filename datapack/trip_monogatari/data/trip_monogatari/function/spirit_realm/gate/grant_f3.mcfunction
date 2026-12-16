scoreboard players set @s tm.sr_f3 1
scoreboard players set @s tm.sr_frags 3
loot give @s loot trip_monogatari:item/spirit/spirit_fragment_3
playsound minecraft:ui.toast.challenge_complete player @s ~ ~ ~ 0.9 1.1
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Đã đủ 3/3 Mảnh Linh Giới! Hãy mang tới Ancient Spirit Shrine để kích hoạt Spirit Gate!","color":"green","bold":true}]
