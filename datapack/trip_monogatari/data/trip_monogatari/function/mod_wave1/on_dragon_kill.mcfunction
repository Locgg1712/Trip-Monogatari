advancement revoke @s only trip_monogatari:event/wave1_dragon_egg
scoreboard players add #dragon_kills tm.misc 1
execute if score #dragon_kills tm.misc matches 2.. run give @s minecraft:dragon_egg 1
execute if score #dragon_kills tm.misc matches 2.. run tellraw @s [{"text":"✦ [More Dragon Eggs] ","color":"light_purple","bold":true},{"text":"Bạn nhận thêm 1 Trứng Rồng từ lần hạ gục Ender Dragon!","color":"aqua"}]
