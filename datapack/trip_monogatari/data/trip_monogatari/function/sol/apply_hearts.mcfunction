attribute @s minecraft:max_health modifier remove trip_monogatari:sol_hearts
execute if score @s tm.sol_count matches 4..7 run attribute @s minecraft:max_health modifier add trip_monogatari:sol_hearts 2 add_value
execute if score @s tm.sol_count matches 4 run tellraw @s [{"text":"❤ [Ăn Đa Dạng • SOL] ","color":"red","bold":true},{"text":"Chúc mừng! Tổng thưởng máu tối đa: ","color":"white"},{"text":"+1 Tim (+2 HP)!","color":"red","bold":true}]
execute if score @s tm.sol_count matches 8..11 run attribute @s minecraft:max_health modifier add trip_monogatari:sol_hearts 4 add_value
execute if score @s tm.sol_count matches 8 run tellraw @s [{"text":"❤ [Ăn Đa Dạng • SOL] ","color":"red","bold":true},{"text":"Chúc mừng! Tổng thưởng máu tối đa: ","color":"white"},{"text":"+2 Tim (+4 HP)!","color":"red","bold":true}]
execute if score @s tm.sol_count matches 12..15 run attribute @s minecraft:max_health modifier add trip_monogatari:sol_hearts 6 add_value
execute if score @s tm.sol_count matches 12 run tellraw @s [{"text":"❤ [Ăn Đa Dạng • SOL] ","color":"red","bold":true},{"text":"Chúc mừng! Tổng thưởng máu tối đa: ","color":"white"},{"text":"+3 Tim (+6 HP)!","color":"red","bold":true}]
execute if score @s tm.sol_count matches 16..19 run attribute @s minecraft:max_health modifier add trip_monogatari:sol_hearts 8 add_value
execute if score @s tm.sol_count matches 16 run tellraw @s [{"text":"❤ [Ăn Đa Dạng • SOL] ","color":"red","bold":true},{"text":"Chúc mừng! Tổng thưởng máu tối đa: ","color":"white"},{"text":"+4 Tim (+8 HP)!","color":"red","bold":true}]
execute if score @s tm.sol_count matches 20..23 run attribute @s minecraft:max_health modifier add trip_monogatari:sol_hearts 10 add_value
execute if score @s tm.sol_count matches 20 run tellraw @s [{"text":"❤ [Ăn Đa Dạng • SOL] ","color":"red","bold":true},{"text":"Chúc mừng! Tổng thưởng máu tối đa: ","color":"white"},{"text":"+5 Tim (+10 HP)!","color":"red","bold":true}]
execute if score @s tm.sol_count matches 24..27 run attribute @s minecraft:max_health modifier add trip_monogatari:sol_hearts 12 add_value
execute if score @s tm.sol_count matches 24 run tellraw @s [{"text":"❤ [Ăn Đa Dạng • SOL] ","color":"red","bold":true},{"text":"Chúc mừng! Tổng thưởng máu tối đa: ","color":"white"},{"text":"+6 Tim (+12 HP)!","color":"red","bold":true}]
execute if score @s tm.sol_count matches 28..31 run attribute @s minecraft:max_health modifier add trip_monogatari:sol_hearts 14 add_value
execute if score @s tm.sol_count matches 28 run tellraw @s [{"text":"❤ [Ăn Đa Dạng • SOL] ","color":"red","bold":true},{"text":"Chúc mừng! Tổng thưởng máu tối đa: ","color":"white"},{"text":"+7 Tim (+14 HP)!","color":"red","bold":true}]
execute if score @s tm.sol_count matches 32..35 run attribute @s minecraft:max_health modifier add trip_monogatari:sol_hearts 16 add_value
execute if score @s tm.sol_count matches 32 run tellraw @s [{"text":"❤ [Ăn Đa Dạng • SOL] ","color":"red","bold":true},{"text":"Chúc mừng! Tổng thưởng máu tối đa: ","color":"white"},{"text":"+8 Tim (+16 HP)!","color":"red","bold":true}]
execute if score @s tm.sol_count matches 36..39 run attribute @s minecraft:max_health modifier add trip_monogatari:sol_hearts 18 add_value
execute if score @s tm.sol_count matches 36 run tellraw @s [{"text":"❤ [Ăn Đa Dạng • SOL] ","color":"red","bold":true},{"text":"Chúc mừng! Tổng thưởng máu tối đa: ","color":"white"},{"text":"+9 Tim (+18 HP)!","color":"red","bold":true}]
execute if score @s tm.sol_count matches 40.. run attribute @s minecraft:max_health modifier add trip_monogatari:sol_hearts 20 add_value
execute if score @s tm.sol_count matches 40 run tellraw @s [{"text":"❤ [Ăn Đa Dạng • SOL] ","color":"red","bold":true},{"text":"Chúc mừng! Tổng thưởng máu tối đa: ","color":"white"},{"text":"+10 Tim (+20 HP)!","color":"red","bold":true}]
