particle minecraft:portal ~ ~1 ~ 0.4 0.7 0.4 0.1 25
$execute in $(dim) run tp @s $(x) $(y) $(z)
execute at @s run playsound minecraft:entity.enderman.teleport master @s ~ ~ ~ 0.9 1.0
execute at @s run particle minecraft:portal ~ ~1 ~ 0.4 0.7 0.4 0.1 30
tellraw @s [{"text":"[Waystone] ","color":"aqua","bold":true},{"text":"Dịch chuyển thành công! (Hồi chiêu 45s)","color":"green"}]
