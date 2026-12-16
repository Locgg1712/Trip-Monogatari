$execute if entity @a[limit=1] in minecraft:overworld run tp @s $(x) $(y) $(z)
effect give @s minecraft:slow_falling 4 0 true
playsound minecraft:block.portal.travel player @s ~ ~ ~ 0.6 1.0
tellraw @s [{"text":"[Spirit Realm] ","color":"aqua","bold":true},{"text":"Bạn đã trở về điểm xuất phát Overworld an toàn.","color":"green"}]
