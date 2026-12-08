scoreboard players add @s tm.sol_count 1
playsound minecraft:entity.player.burp master @s ~ ~ ~ 0.6 1.25
tellraw @s [{"text":"✦ [Ăn Đa Dạng • SOL] ","color":"green","bold":true},{"text":"Món ăn mới! Đã thưởng thức ","color":"gray"},{"score":{"name":"@s","objective":"tm.sol_count"},"color":"gold","bold":true},{"text":"/40 món (mỗi 4 món +1 Tim tối đa).","color":"gray"}]
function trip_monogatari:sol/apply_hearts
